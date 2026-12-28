// Thumb's "system" hue for Jetpack Compose: the person's wallpaper colours, for the surfaces the
// system owns (widgets, the tile, the themed icon). Inside the app, Thumb keeps its own hues.
// Not compiled or run on a device yet.
package design.thumb

import android.os.Build
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.material3.dynamicDarkColorScheme
import androidx.compose.material3.dynamicLightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.Immutable
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext

/** The four steps every Thumb hue has. */
@Immutable
data class ThumbHue(val wash: Color, val tint: Color, val solid: Color, val ink: Color)

object ThumbHues {
    val NeutralLight = ThumbHue(wash = Color(0xFFF4F4F2), tint = Color(0xFFE8E8E5), solid = Color(0xFF0E0E10), ink = Color(0xFF0E0E10))
    val NeutralDark = ThumbHue(wash = Color(0xFF1F1F22), tint = Color(0xFF2C2C30), solid = Color(0xFFF4F4F2), ink = Color(0xFFF4F4F2))
}

/** Wallpaper colours on Android 12 and up; Thumb's neutral below that. */
@Composable
fun thumbSystemHue(): ThumbHue {
    val dark = isSystemInDarkTheme()
    if (Build.VERSION.SDK_INT < Build.VERSION_CODES.S) return if (dark) ThumbHues.NeutralDark else ThumbHues.NeutralLight
    val context = LocalContext.current
    val scheme = if (dark) dynamicDarkColorScheme(context) else dynamicLightColorScheme(context)
    return ThumbHue(wash = scheme.surfaceContainer, tint = scheme.primaryContainer, solid = scheme.primary, ink = scheme.onPrimaryContainer)
}
