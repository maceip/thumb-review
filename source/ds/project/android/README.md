# Thumb for Android (Jetpack Compose)

Four files to copy into an app module. Package `design.thumb`.

| File | What it is | Status |
|---|---|---|
| `glass.agsl` | The glass shader: edge lens, body fill, rim, float shadow, up to 8 pieces in one pass. | Compiled and rendered with Skia's runtime-effect compiler (CanvasKit), light and dark, over a busy backdrop. |
| `ThumbGlass.kt` | `ThumbGlassHost` and `Modifier.thumbGlass()`. Carries the same shader text. | Written, not compiled, not run on a device. |
| `ThumbMotion.kt` | The six springs and `Modifier.thumbPress()`. | Written, not compiled. |
| `ThumbSystemHue.kt` | Wallpaper colours as a Thumb hue. | Written, not compiled. |

Needs: Compose UI and Foundation, Material 3 (for the dynamic colour scheme only), minSdk any; the shader runs on Android 13 (API 33) and up and falls back to a plain surface with a hairline below that.

To bring it up:

1. Drop the files in, wrap one screen in `ThumbGlassHost`, and put a 64dp `Row` with `Modifier.thumbGlass(strong = true)` at the bottom.
2. Scroll busy content under it. The edge should bend the content; the body should stay readable.
3. Wire `enabled` to the person's "Reduce blur effects" choice, and check the fallback.
4. Then check frame time while scrolling on a mid-range phone. The shader samples the content five times per glass pixel and once elsewhere.

Not here yet: haptics helpers, the widgets (Glance) and the Quick Settings tile service. The design system specifies all three.
