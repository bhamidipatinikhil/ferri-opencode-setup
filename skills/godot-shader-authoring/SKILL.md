---
name: godot-shader-authoring
description: Use when writing or debugging Godot shaders - canvas_item 2D effects, spatial 3D materials, particle shaders, post-processing, dissolve, outline, hit flash, water, palette swaps, or shader performance - and when routing shader work to the right Godot skills, MCP tools, and docs.
---

# Godot Shader Authoring (middleware)

Shader work spans several skills, MCP servers, and tools. This skill is the router plus the core shader knowledge; load the routed skill before doing its part.

## Route first

| Need | Load / use |
|---|---|
| GDScript that drives shader parameters | `godot` |
| Embed a ShaderMaterial in a scene | `godot-scene`, `godot-tscn-format` |
| Convert Godot 3 shader syntax to 4.x | `godot-convert-shaders` |
| Live visual iteration in the editor | godot-mcp (when connected) |
| Official shader reference or version check | `docs-researcher` + `donsetch`/`exa` |
| Performance / draw calls / overdraw | `godot-profile-performance`, `godot-optimize-rendering` |
| Tilemap blending / terrain shaders | `godot-tilemap-authoring` |
| Particle system authoring | this skill + `godot-setup-animationtree` for the node setup |
| UI shader on a Control | `godot-scene` + this skill |

If godot-mcp is not connected, edit the `.gdshader`/`.tres` files directly and verify by running the project.

## Version and renderer check

1. `godot --version` - local engine is 4.6.3.
2. Read the renderer in `project.godot`: `forward_plus`, `mobile`, or `gl_compatibility`.
3. Never use a shader feature the target renderer or engine version does not support. Verify in the official docs when unsure.

`gl_compatibility` supports fewer features than `forward_plus` (no advanced global illumination, SDFGI, volumetric fog, or compute-heavy effects). 2D shaders work in all renderers.

## Shader types

| Type | Use | Entry functions |
|---|---|---|
| `canvas_item` | 2D sprites, UI, tilemaps, post-processing | `vertex`, `fragment`, `light` |
| `spatial` | 3D materials | `vertex`, `fragment`, `light` |
| `particles` | GPUParticles2D/3D behavior | `start`, `process` |
| `sky` | sky background | `sky` |
| `fog` | volumetric fog (renderer-dependent) | `fog` |

Start every file with the type:

```glsl
shader_type canvas_item;
```

## Canvas item essentials (2D)

```glsl
shader_type canvas_item;

uniform vec4 tint : source_color = vec4(1.0);
uniform float intensity : hint_range(0.0, 1.0) = 1.0;

void fragment() {
    vec4 tex = texture(TEXTURE, UV);
    COLOR = tex * tint;
    COLOR.a *= intensity;
}
```

Key built-ins in `fragment()`: `COLOR` (in/out), `UV`, `TEXTURE`, `TEXTURE_PIXEL_SIZE`, `FRAGCOORD`, `SCREEN_UV`, `SCREEN_PIXEL_SIZE`, `TIME`.

- Vertex stage: `VERTEX`, `UV`, `COLOR`, `POINT_SIZE`.
- `discard;` drops the pixel (use sparingly; it breaks early-z on some hardware).
- `TEXTURE_PIXEL_SIZE` is the size of one texel in UV space - use it for outlines and pixel-accurate effects.

## Screen texture / post-processing (Godot 4 syntax)

Godot 4 removed the old `SCREEN_TEXTURE` built-in. Declare a uniform:

```glsl
shader_type canvas_item;

uniform sampler2D screen_texture : hint_screen_texture, repeat_disable, filter_nearest;

void fragment() {
    vec3 col = texture(screen_texture, SCREEN_UV).rgb;
    COLOR = vec4(1.0 - col, 1.0);   // invert example
}
```

Apply it to a full-screen `ColorRect` (or the last node in the 2D stack) with a `ShaderMaterial`. If the screen read comes back empty in 2D, add a `BackBufferCopy` node before the effect.

## Common 2D patterns

### Hit flash

```glsl
shader_type canvas_item;

uniform vec4 flash_color : source_color = vec4(1.0);
uniform float flash_amount : hint_range(0.0, 1.0) = 0.0;

void fragment() {
    vec4 tex = texture(TEXTURE, UV);
    tex.rgb = mix(tex.rgb, flash_color.rgb, flash_amount);
    COLOR = tex;
}
```

Drive `flash_amount` from GDScript with a tween: `material.set_shader_parameter("flash_amount", 1.0)`.

### Outline

```glsl
shader_type canvas_item;

uniform vec4 outline_color : source_color = vec4(0.0, 0.0, 0.0, 1.0);
uniform float outline_size : hint_range(0.0, 8.0) = 1.0;

void fragment() {
    vec4 tex = texture(TEXTURE, UV);
    vec2 px = TEXTURE_PIXEL_SIZE * outline_size;
    float alpha = 0.0;
    alpha = max(alpha, texture(TEXTURE, UV + vec2(px.x, 0.0)).a);
    alpha = max(alpha, texture(TEXTURE, UV - vec2(px.x, 0.0)).a);
    alpha = max(alpha, texture(TEXTURE, UV + vec2(0.0, px.y)).a);
    alpha = max(alpha, texture(TEXTURE, UV - vec2(0.0, px.y)).a);
    COLOR = mix(outline_color, tex, tex.a);
    COLOR.a = max(tex.a, alpha * (1.0 - tex.a));
}
```

### Dissolve with edge glow

```glsl
shader_type canvas_item;

uniform sampler2D noise_tex : hint_default_white, repeat_enable;
uniform float threshold : hint_range(0.0, 1.0) = 0.0;
uniform vec4 edge_color : source_color = vec4(1.0, 0.4, 0.1, 1.0);

void fragment() {
    vec4 tex = texture(TEXTURE, UV);
    float n = texture(noise_tex, UV).r;
    if (n < threshold) {
        discard;
    }
    float edge = smoothstep(threshold, threshold + 0.05, n);
    COLOR = mix(edge_color, tex, edge);
}
```

Animate `threshold` from 0 to 1. Use a seamless noise texture (FastNoiseLite saved as a texture) to avoid visible tiling.

### Scrolling water

```glsl
shader_type canvas_item;

uniform sampler2D wave_tex : hint_default_white, repeat_enable;
uniform float speed : hint_range(0.0, 2.0) = 0.2;
uniform vec4 water_tint : source_color = vec4(0.2, 0.5, 0.8, 0.8);

void fragment() {
    vec2 uv = UV;
    uv.x += TIME * speed;
    float wave = texture(wave_tex, uv * 2.0).r;
    vec2 distorted = UV + vec2(wave * 0.02, wave * 0.04);
    vec4 tex = texture(TEXTURE, distorted);
    COLOR = vec4(mix(tex.rgb, water_tint.rgb, water_tint.a), tex.a);
}
```

## Spatial shaders (3D)

```glsl
shader_type spatial;

uniform vec4 albedo_color : source_color = vec4(1.0);
uniform float roughness_value : hint_range(0.0, 1.0) = 0.5;

void fragment() {
    ALBEDO = albedo_color.rgb;
    ROUGHNESS = roughness_value;
    METALLIC = 0.0;
}
```

Common fragment outputs: `ALBEDO`, `ALPHA`, `METALLIC`, `ROUGHNESS`, `SPECULAR`, `EMISSION`, `NORMAL_MAP`, `AO`, `RIM`. Vertex inputs/outputs: `VERTEX`, `NORMAL`, `TANGENT`, `UV`, `COLOR`.

Render modes worth knowing: `unshaded`, `cull_disabled`, `depth_draw_opaque`, `blend_add`, `blend_mix`, `vertex_lighting` (mobile).

## Particle shaders

```glsl
shader_type particles;

uniform vec4 start_color : source_color = vec4(1.0);

void start() {
    TRANSFORM.origin = vec3(0.0);
    VELOCITY = vec3(randf_range(-1.0, 1.0), 2.0, 0.0);
    COLOR = start_color;
}

void process() {
    VELOCITY.y -= 9.8 * DELTA;
    TRANSFORM.origin += VELOCITY * DELTA;
    COLOR.a = clamp(1.0 - (TIME - LIFETIME) / 1.0, 0.0, 1.0);
}
```

`start()` runs on emission; `process()` runs every frame. Built-ins include `TRANSFORM`, `VELOCITY`, `COLOR`, `CUSTOM`, `LIFETIME`, `DELTA`, `INDEX`, `NUMBER`, `TIME`.

## Uniform hints

```glsl
uniform vec4 color : source_color = vec4(1.0);
uniform float amount : hint_range(0.0, 1.0) = 0.5;
uniform sampler2D noise : hint_default_white, repeat_enable, filter_linear_mipmap;
uniform sampler2D screen : hint_screen_texture, repeat_disable, filter_nearest;
uniform vec4 tint_array[4];   // fixed-size array
```

Set values from code:

```gdscript
var material: ShaderMaterial = $Sprite2D.material as ShaderMaterial
material.set_shader_parameter("threshold", 0.5)
```

Per-instance uniforms (`instance uniform`) exist in newer 4.x releases; verify the version before using them.

## Performance rules

- Minimize texture samples and dependent texture reads.
- Avoid branches where `mix`/`step`/`smoothstep` work.
- Avoid `discard` on mobile/tile GPUs unless needed.
- Don't sample the screen texture unless the effect truly needs it.
- Reuse materials; each unique ShaderMaterial is a separate draw state.
- Profile with `godot-profile-performance` before and after.

## Anti-patterns

- Godot 3 syntax: `SCREEN_TEXTURE`, `hint_color`, `texture2D()`, `varying` declared without use.
- Hand-editing shader cache files under `.godot/`.
- Writing a visual shader for logic that should be a diffable `.gdshader` file.
- Using `forward_plus`-only features in a `gl_compatibility` project.
- Forgetting `source_color` on color uniforms (the picker is wrong without it).
- Setting shader parameters every frame when the value did not change.

## Verification

1. The shader compiles with no errors in the Output panel.
2. The visual result is checked in the running game (screenshot via godot-mcp or playwright for web builds).
3. Parameters are exposed with sensible defaults and ranges.
4. Performance measured before/after for heavy effects.
5. The `.gdshader` and its `.tres` material are committed; no generated cache files are committed.

Report using the template in `game-studio-director/SKILL.md`.
