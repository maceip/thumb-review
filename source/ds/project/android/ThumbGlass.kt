// Thumb glass for Jetpack Compose.
//
// One shader over the content layer draws every piece of floating glass at once: the edge lens,
// the body fill, the rim and the float shadow. The shader text below is the same file as glass.agsl,
// which was compiled and rendered with Skia's runtime-effect compiler. This Kotlin has NOT been
// compiled or run on a device yet: treat it as a first build to bring up, not a tested library.
//
// Use:
//   ThumbGlassHost(
//       modifier = Modifier.fillMaxSize(),
//       colors = if (isSystemInDarkTheme()) ThumbGlassDefaults.Dark else ThumbGlassDefaults.Light,
//       content = { /* the scrolling screen */ },
//       floating = { Row(Modifier.align(Alignment.BottomCenter).height(64.dp).thumbGlass(strong = true)) { /* composer */ } },
//   )
//
// Needs Android 13 (API 33) for RuntimeShader as a RenderEffect. Below that, or with enabled = false
// (wire this to the person's "Reduce blur effects" choice), each piece is a plain surface with a hairline.
package design.thumb

import android.graphics.RenderEffect
import android.graphics.RuntimeShader
import android.os.Build
import androidx.annotation.RequiresApi
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxScope
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.Immutable
import androidx.compose.runtime.Stable
import androidx.compose.runtime.compositionLocalOf
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateMapOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.composed
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Rect
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asComposeRenderEffect
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.layout.boundsInRoot
import androidx.compose.ui.layout.onGloballyPositioned
import androidx.compose.ui.layout.positionInRoot
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp

/** The fills of the glass. Straight alpha. Values match Thumb's glass tokens. */
@Immutable
data class ThumbGlassColors(
    val edge: Color,        // thin fill of the outer band, where the backdrop bends
    val body: Color,        // fill of the body: icons and ink text only
    val strong: Color,      // fill of the body under a line of reading text
    val rimLight: Color,
    val rimShade: Color,
    val shadow: Color,
    val fallback: Color,    // the plain surface used when the shader is off
    val fallbackLine: Color,
)

object ThumbGlassDefaults {
    val Light = ThumbGlassColors(
        edge = Color(1f, 1f, 1f, 0.30f), body = Color(1f, 1f, 1f, 0.72f), strong = Color(1f, 1f, 1f, 0.874f),
        rimLight = Color(1f, 1f, 1f, 0.95f), rimShade = Color(0xFF0E0E10).copy(alpha = 0.14f),
        shadow = Color(0xFF0E0E10).copy(alpha = 0.12f), fallback = Color(0xFFFFFFFF), fallbackLine = Color(0xFF8C8C88),
    )
    val Dark = ThumbGlassColors(
        edge = Color(0xFF1F1F22).copy(alpha = 0.40f), body = Color(0xFF1F1F22).copy(alpha = 0.82f), strong = Color(0xFF1F1F22).copy(alpha = 0.92f),
        rimLight = Color(1f, 1f, 1f, 0.28f), rimShade = Color(0f, 0f, 0f, 0.55f),
        shadow = Color(0f, 0f, 0f, 0.5f), fallback = Color(0xFF18181A), fallbackLine = Color(0xFF77777B),
    )

    /** True where the shader can run. */
    val supported: Boolean get() = Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU

    /** The shader draws at most this many pieces. Thumb allows two per screen. */
    const val MaxPieces = 8
}

internal data class GlassPiece(val bounds: Rect, val radiusPx: Float, val strong: Boolean)

@Stable
internal class ThumbGlassState {
    var hostOrigin by mutableStateOf(Offset.Zero)
    val pieces = mutableStateMapOf<Any, GlassPiece>()
}

internal class ThumbGlassContext(val state: ThumbGlassState, val colors: ThumbGlassColors, val enabled: Boolean)

internal val LocalThumbGlass = compositionLocalOf<ThumbGlassContext?> { null }

/**
 * Two layers. [content] is the flat, scrolling screen. [floating] holds the controls above it;
 * anything there marked with [thumbGlass] is drawn as glass over the content.
 */
@Composable
fun ThumbGlassHost(
    modifier: Modifier = Modifier,
    colors: ThumbGlassColors = ThumbGlassDefaults.Light,
    enabled: Boolean = ThumbGlassDefaults.supported,
    content: @Composable BoxScope.() -> Unit,
    floating: @Composable BoxScope.() -> Unit,
) {
    val state = remember { ThumbGlassState() }
    val on = enabled && ThumbGlassDefaults.supported
    Box(modifier.onGloballyPositioned { state.hostOrigin = it.positionInRoot() }) {
        val layer = if (on && Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) Modifier.thumbGlassLayer(state, colors) else Modifier
        Box(Modifier.fillMaxSize().then(layer), content = content)
        CompositionLocalProvider(LocalThumbGlass provides ThumbGlassContext(state, colors, on)) {
            Box(Modifier.fillMaxSize(), content = floating)
        }
    }
}

/**
 * Marks this composable as a piece of glass. It draws nothing itself: the host's shader paints the
 * glass into the content layer exactly under it. Give it a size (64dp tall for a bar) and put ink
 * content inside. [cornerRadius] null means a pill. [strong] when it carries a line of reading text.
 *
 * Bounds are read at layout. A piece that moves by graphicsLayer alone (a press scale) keeps its
 * resting outline, which is what Thumb wants: the glass stays still while the control reacts.
 */
fun Modifier.thumbGlass(cornerRadius: Dp? = null, strong: Boolean = false): Modifier = composed {
    val ctx = LocalThumbGlass.current
    val key = remember { Any() }
    val density = LocalDensity.current
    DisposableEffect(ctx) { onDispose { ctx?.state?.pieces?.remove(key) } }
    if (ctx == null || !ctx.enabled) {
        val shape = if (cornerRadius == null) RoundedCornerShape(percent = 50) else RoundedCornerShape(cornerRadius)
        val colors = ctx?.colors ?: ThumbGlassDefaults.Light
        return@composed background(colors.fallback, shape).border(1.dp, colors.fallbackLine, shape)
    }
    onGloballyPositioned { coordinates ->
        val origin = ctx.state.hostOrigin
        val bounds = coordinates.boundsInRoot().translate(-origin.x, -origin.y)
        val radius = if (cornerRadius == null) bounds.height / 2f else with(density) { cornerRadius.toPx() }
        val piece = GlassPiece(bounds, radius, strong)
        if (ctx.state.pieces[key] != piece) ctx.state.pieces[key] = piece
    }
}

@RequiresApi(Build.VERSION_CODES.TIRAMISU)
private fun Modifier.thumbGlassLayer(state: ThumbGlassState, colors: ThumbGlassColors): Modifier = composed {
    val shader = remember { RuntimeShader(THUMB_GLASS_AGSL) }
    graphicsLayer {
        // Reading the map here makes the layer redraw when a piece appears, moves or goes.
        val pieces = state.pieces.values.take(ThumbGlassDefaults.MaxPieces)
        val rects = FloatArray(ThumbGlassDefaults.MaxPieces * 4)
        val radii = FloatArray(ThumbGlassDefaults.MaxPieces)
        val strong = FloatArray(ThumbGlassDefaults.MaxPieces)
        pieces.forEachIndexed { i, p ->
            rects[i * 4] = p.bounds.left; rects[i * 4 + 1] = p.bounds.top
            rects[i * 4 + 2] = p.bounds.width; rects[i * 4 + 3] = p.bounds.height
            radii[i] = p.radiusPx
            strong[i] = if (p.strong) 1f else 0f
        }
        shader.setFloatUniform("count", pieces.size.toFloat())
        shader.setFloatUniform("rects", rects)
        shader.setFloatUniform("radii", radii)
        shader.setFloatUniform("strong", strong)
        shader.setFloatUniform("density", density)
        shader.setColor("edgeTint", colors.edge)
        shader.setColor("bodyTint", colors.body)
        shader.setColor("strongTint", colors.strong)
        shader.setColor("rimLight", colors.rimLight)
        shader.setColor("rimShade", colors.rimShade)
        shader.setColor("shadow", colors.shadow)
        renderEffect = RenderEffect.createRuntimeShaderEffect(shader, "content").asComposeRenderEffect()
    }
}

@RequiresApi(Build.VERSION_CODES.TIRAMISU)
private fun RuntimeShader.setColor(name: String, color: Color) = setFloatUniform(name, color.red, color.green, color.blue, color.alpha)

private const val THUMB_GLASS_AGSL = """
// Thumb glass. One shader over the content layer draws every piece of floating glass at once.
// AGSL (Android 13+, RuntimeShader). Sizes arrive in px; the host multiplies dp by density.
//
// For each pixel: find the nearest glass shape (rounded rectangles, merged by distance).
// Outside all of them the content passes through untouched. Inside, the edge band bends the
// content toward the middle of the shape (a lens about a fifth of the shape's height), the
// body is softened and filled so text on it holds contrast, and a thin rim is lit from above.

uniform shader content;
uniform float count;        // shapes in use, 0 to 8
uniform float4 rects[8];    // left, top, width, height
uniform float radii[8];     // corner radius
uniform float strong[8];    // 1 where the glass carries a line of reading text
uniform float density;      // px per dp
uniform float4 edgeTint;    // thin fill of the outer band (straight alpha)
uniform float4 bodyTint;    // fill of the body
uniform float4 strongTint;  // fill of the body under reading text
uniform float4 rimLight;    // lit edge
uniform float4 rimShade;    // far edge
uniform float4 shadow;      // the float shadow under each piece

float roundRect(float2 p, float2 halfSize, float r) {
    float2 q = abs(p) - halfSize + r;
    return length(max(q, float2(0.0))) + min(max(q.x, q.y), 0.0) - r;
}

// Signed distance to the union of the shapes: negative inside.
float field(float2 xy) {
    float d = 1000000.0;
    for (int i = 0; i < 8; i++) {
        if (float(i) < count) {
            float2 halfSize = rects[i].zw * 0.5;
            float r = min(radii[i], min(halfSize.x, halfSize.y));
            d = min(d, roundRect(xy - (rects[i].xy + halfSize), halfSize, r));
        }
    }
    return d;
}

half4 main(float2 xy) {
    half4 base = content.eval(xy);
    if (count < 0.5) { return base; }

    // nearest shape: its height sets the bevel, its flag picks the fill
    float d = 1000000.0;
    float height = 0.0;
    float isStrong = 0.0;
    for (int i = 0; i < 8; i++) {
        if (float(i) < count) {
            float2 halfSize = rects[i].zw * 0.5;
            float r = min(radii[i], min(halfSize.x, halfSize.y));
            float di = roundRect(xy - (rects[i].xy + halfSize), halfSize, r);
            if (di < d) { d = di; height = rects[i].w; isStrong = strong[i]; }
        }
    }
    if (d >= 0.0) {
        // outside: only the soft shadow the piece casts, dropped 6dp
        float s = max(field(xy - float2(0.0, 6.0 * density)), 0.0);
        float a = shadow.a * (1.0 - smoothstep(0.0, 22.0 * density, s));
        return half4(mix(float3(base.rgb), shadow.rgb, a), base.a);
    }

    float depth = -d;
    float bevel = clamp(height / 5.0, 5.0 * density, 14.0 * density);

    // outward normal from the distance field
    float2 n = float2(field(xy + float2(1.0, 0.0)) - field(xy - float2(1.0, 0.0)),
                      field(xy + float2(0.0, 1.0)) - field(xy - float2(0.0, 1.0)));
    float len = length(n);
    n = len > 0.0001 ? n / len : float2(0.0);

    // the lens: strongest at the rim, gone where the body starts
    float t = clamp(1.0 - depth / bevel, 0.0, 1.0);
    float2 at = xy - n * (t * t * bevel * 0.85);

    // a low blur, five taps
    float b = 2.0 * density;
    half4 c = content.eval(at) * 0.36
            + (content.eval(at + float2(b, 0.0)) + content.eval(at - float2(b, 0.0))
             + content.eval(at + float2(0.0, b)) + content.eval(at - float2(0.0, b))) * 0.16;

    // fill: thin in the edge band, fuller in the body
    float body = smoothstep(0.0, 1.0, clamp(depth / (bevel * 1.2), 0.0, 1.0));
    float4 inner = mix(bodyTint, strongTint, isStrong);
    float4 fill = mix(edgeTint, inner, body);
    float3 rgb = mix(float3(c.rgb), fill.rgb, fill.a);

    // rim: lit from the top and leading side, shaded opposite
    float lit = dot(n, normalize(float2(-0.45, -1.0)));
    float edge = 1.0 - smoothstep(0.0, 1.25 * density, depth);
    float4 rim = lit > 0.0 ? rimLight : rimShade;
    rgb = mix(rgb, rim.rgb, edge * rim.a * abs(lit));

    // one pixel of antialiasing against the untouched content
    float aa = clamp(depth, 0.0, 1.0);
    return half4(mix(float3(base.rgb), rgb, aa), 1.0);
}
"""
