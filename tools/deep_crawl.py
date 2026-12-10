#!/usr/bin/env python3
"""deep_crawl.py — bulk research crawler: multi-page site crawls saved as clean Markdown.

Part of the tiered research stack (SearXNG discovery -> Camoufox MCP /
this runner). Writes one numbered ``.md`` file per page plus an ``_index.md``
manifest, so the model can grep/read selectively without blowing up context.

Usage:
    <venv>/bin/python deep_crawl.py --urls "https://docs.a.com/x,https://docs.a.com/y" \\
        [--allow-pattern 'docs\\.a\\.com/.*'] [--max-pages 15] [--concurrency 2]
        [--stealth] [--out-dir /tmp/opencode-research/2026-12-10-docs]

Engines:
    standard (default) .. Crawlee ``PlaywrightCrawler`` (stock Chromium).
    stealth (--stealth) . Camoufox ``AsyncNewBrowser`` page loads (same
                         frontier/extraction/output code). Use for
                         Cloudflare/WAF/anti-bot targets.

Environment notes (NixOS/FHS):
    The Camoufox browser binary needs system runtime libs. Launch with e.g.
        LD_LIBRARY_PATH="$HOME/.nix-profile/lib:/run/current-system/sw/lib"
    Headless is forced ON in both engines, so no Xvfb is required here.
"""

from __future__ import annotations

import argparse
import asyncio
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urldefrag, urljoin, urlparse

VENV_PYTHON = (
    Path.home() / ".local" / "share" / "opencode-research-venv" / "bin" / "python"
)


# --------------------------------------------------------------------------- #
# Extraction                                                                   #
# --------------------------------------------------------------------------- #
def extract_markdown(html: str, url: str) -> tuple[str, str]:
    """Return (title, markdown) for a page. Never raises: falls back to text."""
    from bs4 import BeautifulSoup

    soup = BeautifulSoup(html, "html.parser")
    title_tag = soup.find("title")
    title = title_tag.get_text(strip=True) if title_tag else url

    # 1) Trafilatura main-article Markdown (best signal-to-noise).
    try:
        import trafilatura

        md = trafilatura.extract(
            html,
            include_tables=True,
            include_images=False,
            include_links=True,
            output_format="markdown",
        )
        doc = trafilatura.bare_extraction(html, include_comments=False)
        if doc and getattr(doc, "title", None):
            title = doc.title
        if md and len(md.strip()) > 200:
            return title, md.strip()
    except Exception:
        pass

    # 2) Markdownify the <article>/<main> node, else pruned <body>.
    try:
        from markdownify import markdownify as mdify

        node = soup.find("article") or soup.find("main") or soup.body or soup
        for tag in node.find_all(
            ["script", "style", "nav", "header", "footer", "aside"]
        ):
            tag.decompose()
        md = mdify(str(node), heading_style="ATX").strip()
        if len(md) > 200:
            return title, md
    except Exception:
        pass

    # 3) Plain-text fallback so the page is never lost.
    try:
        import trafilatura

        text = trafilatura.extract(html) or ""
    except Exception:
        text = ""
    if not text.strip():
        text = soup.get_text(separator="\n", strip=True)
    return title, text.strip() or "(empty page)"


def extract_links(html: str, base_url: str) -> list[str]:
    """Same-document absolute HTTP(S) links, de-duplicated, order-preserved."""
    from bs4 import BeautifulSoup

    seen: list[str] = []
    for a in BeautifulSoup(html, "html.parser").find_all("a", href=True):
        href = urldefrag(urljoin(base_url, a["href"].strip()))[0]
        if href.startswith(("http://", "https://")) and href not in seen:
            seen.append(href)
    return seen


def slug_for(url: str) -> str:
    p = urlparse(url)
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", (p.netloc + p.path).strip("-/"))[:60].strip(
        "-"
    )
    return slug or "page"


# --------------------------------------------------------------------------- #
# Output                                                                       #
# --------------------------------------------------------------------------- #
class Recorder:
    """Thread-through-everything crawl state: numbering, files, manifest rows."""

    def __init__(self, out_dir: Path, max_pages: int):
        self.out_dir = out_dir
        self.out_dir.mkdir(parents=True, exist_ok=True)
        self.max_pages = max_pages
        self.n = 0
        self.rows: list[dict] = []
        self.seen: set[str] = set()

    def full(self) -> bool:
        return self.n >= self.max_pages

    def save(self, url: str, status: int | str, html: str) -> Path | None:
        if url in self.seen or self.full():
            return None
        self.seen.add(url)
        self.n += 1
        title, md = extract_markdown(html, url)
        path = self.out_dir / f"{self.n:03d}-{slug_for(url)}.md"
        path.write_text(
            f"---\n"
            f"source_url: {url}\n"
            f"title: {title}\n"
            f"http_status: {status}\n"
            f"crawled_at: {datetime.now(timezone.utc).isoformat()}\n"
            f"---\n\n# {title}\n\n{md}\n",
            encoding="utf-8",
        )
        self.rows.append(
            {
                "n": self.n,
                "title": title,
                "url": url,
                "status": status,
                "file": path.name,
            }
        )
        print(f"[{self.n}/{self.max_pages}] {status} {title} <- {url}", flush=True)
        return path

    def write_index(self) -> Path:
        lines = [
            "# Crawl manifest",
            "",
            f"Crawled at: {datetime.now(timezone.utc).isoformat()}",
            f"Pages saved: {len(self.rows)} (cap: {self.max_pages})",
            "",
            "| # | Title | URL | HTTP | File |",
            "|---|-------|-----|------|------|",
        ]
        for r in self.rows:
            lines.append(
                f"| {r['n']} | {r['title']} | {r['url']} | {r['status']} | {r['file']} |"
            )
        index = self.out_dir / "_index.md"
        index.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return index


# --------------------------------------------------------------------------- #
# Engines                                                                      #
# --------------------------------------------------------------------------- #
async def run_standard(
    seeds: list[str], pattern: re.Pattern | None, rec: Recorder, concurrency: int
) -> None:
    """Crawlee PlaywrightCrawler path (stock Chromium)."""
    from crawlee._types import ConcurrencySettings
    from crawlee.crawlers import PlaywrightCrawler, PlaywrightCrawlingContext

    crawler = PlaywrightCrawler(
        headless=True,
        max_request_retries=2,
        max_requests_per_crawl=rec.max_pages,
        concurrency_settings=ConcurrencySettings(
            min_concurrency=1,
            max_concurrency=concurrency,
            desired_concurrency=concurrency,
        ),
    )

    @crawler.router.default_handler
    async def handler(context: PlaywrightCrawlingContext) -> None:
        html = await context.page.content()
        try:
            title = await context.page.title()
        except Exception:
            title = ""
        status = context.response.status if context.response is not None else "n/a"
        rec.save(context.request.url, status, html)
        if title and rec.rows and not rec.rows[-1]["title"]:
            rec.rows[-1]["title"] = title
        if rec.full():
            return
        kwargs: dict = {"strategy": "same-domain", "limit": rec.max_pages}
        if pattern is not None:
            kwargs["include"] = [pattern]
        await context.enqueue_links(**kwargs)  # type: ignore[arg-type]

    await crawler.run(seeds)


async def run_stealth(
    seeds: list[str], pattern: re.Pattern | None, rec: Recorder, concurrency: int
) -> None:
    """Camoufox AsyncNewBrowser path for bot-protected targets."""
    from camoufox.async_api import AsyncNewBrowser
    from playwright.async_api import async_playwright

    async with async_playwright() as p:
        browser = await AsyncNewBrowser(p, headless=True)
        sem = asyncio.Semaphore(concurrency)
        queue = asyncio.Queue[str]()
        for s in seeds:
            queue.put_nowait(s)

        async def visit(url: str, depth: int) -> None:
            async with sem:
                if url in rec.seen or rec.full():
                    queue.task_done()
                    return
                page = await browser.new_page()
                try:
                    try:
                        resp = await page.goto(
                            url, wait_until="domcontentloaded", timeout=45000
                        )
                        status = resp.status if resp else "n/a"
                    except Exception as e:
                        print(f"[error] {url}: {type(e).__name__}: {e}", flush=True)
                        queue.task_done()
                        return
                    try:
                        html = await page.content()
                    except Exception:
                        html = ""
                    if html:
                        rec.save(url, status, html)
                        if depth > 0:
                            for link in extract_links(html, url):
                                if link in rec.seen:
                                    continue
                                if pattern is not None and not pattern.search(link):
                                    continue
                                if urlparse(link).netloc != urlparse(url).netloc:
                                    continue
                                queue.put_nowait(link + f"#d{depth - 1}")
                    queue.task_done()
                finally:
                    await page.close()

        async def worker() -> None:
            while True:
                item = await queue.get()
                if item is None:
                    queue.task_done()
                    return
                if "#" in item and item.rsplit("#d", 1)[-1].isdigit():
                    url, d = item.rsplit("#d", 1)
                    await visit(url, int(d))
                else:
                    await visit(item, 2)

        workers = [asyncio.create_task(worker()) for _ in range(concurrency)]
        await queue.join()
        for _ in workers:
            queue.put_nowait(None)
        await asyncio.gather(*workers)
        try:
            await browser.close()
        except Exception:
            pass


# --------------------------------------------------------------------------- #
# CLI                                                                          #
# --------------------------------------------------------------------------- #
def main() -> int:
    ap = argparse.ArgumentParser(
        description="Deep-crawl URLs to Markdown files + _index.md manifest."
    )
    ap.add_argument("--urls", required=True, help="Comma-separated seed URL(s).")
    ap.add_argument(
        "--allow-pattern",
        default="",
        help="Optional regex: only follow matching links.",
    )
    ap.add_argument("--max-pages", type=int, default=15)
    ap.add_argument("--concurrency", type=int, default=2)
    ap.add_argument(
        "--stealth",
        action="store_true",
        help="Use Camoufox browser (anti-bot targets).",
    )
    ap.add_argument(
        "--out-dir",
        default="",
        help="Output dir (default /tmp/opencode-research/<timestamp>).",
    )
    args = ap.parse_args()

    seeds = [u.strip() for u in args.urls.split(",") if u.strip()]
    if not seeds:
        print("error: --urls produced no URLs", file=sys.stderr)
        return 2
    pattern = re.compile(args.allow_pattern) if args.allow_pattern else None
    out_dir = (
        Path(args.out_dir)
        if args.out_dir
        else (
            Path("/tmp/opencode-research")
            / datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
        )
    )
    rec = Recorder(out_dir, args.max_pages)
    print(
        f"engine={'stealth/camoufox' if args.stealth else 'standard/crawlee'} "
        f"seeds={len(seeds)} max_pages={args.max_pages} concurrency={args.concurrency}",
        flush=True,
    )
    print(f"out_dir={out_dir}", flush=True)

    if args.stealth:
        asyncio.run(run_stealth(seeds, pattern, rec, max(1, args.concurrency)))
    else:
        asyncio.run(run_standard(seeds, pattern, rec, max(1, args.concurrency)))

    index = rec.write_index()
    print(f"saved {len(rec.rows)} page(s); manifest: {index}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
