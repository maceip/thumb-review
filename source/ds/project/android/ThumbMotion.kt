// Thumb motion for Jetpack Compose: the springs, and the press that changes shape instead of rippling.
// Not compiled or run on a device yet.
package design.thumb

import androidx.compose.animation.core.FiniteAnimationSpec
import androidx.compose.animation.core.animateDpAsState
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.spring
import androidx.compose.foundation.interaction.InteractionSource
import androidx.compose.foundation.interaction.collectIsPressedAsState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.composed
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import kotlinx.coroutines.delay

/**
 * Two kinds of spring, three speeds. Spatial springs move position, size and shape and may overshoot
 * a little. Effect springs change colour and opacity and never overshoot. Same numbers as the CSS.
 */
object ThumbMotion {
    fun <T> fastSpatial(): FiniteAnimationSpec<T> = spring(dampingRatio = 0.6f, stiffness = 800f)   // a press
    fun <T> spatial(): FiniteAnimationSpec<T> = spring(dampingRatio = 0.8f, stiffness = 380f)       // a state change, a knob
    fun <T> slowSpatial(): FiniteAnimationSpec<T> = spring(dampingRatio = 0.8f, stiffness = 200f)   // a sheet, a screen
    fun <T> fastEffect(): FiniteAnimationSpec<T> = spring(dampingRatio = 1f, stiffness = 3800f)
    fun <T> effect(): FiniteAnimationSpec<T> = spring(dampingRatio = 1f, stiffness = 1600f)
    fun <T> slowEffect(): FiniteAnimationSpec<T> = spring(dampingRatio = 1f, stiffness = 800f)

    /** The corner a pill squares off to when pressed, by its height. */
    fun pressCorner(height: Dp): Dp = when {
        height <= 36.dp -> 10.dp
        height <= 48.dp -> 14.dp
        height <= 56.dp -> 16.dp
        else -> 20.dp
    }
}

/**
 * Thumb's press: no ripple. The pill squares off to [ThumbMotion.pressCorner] and springs back.
 * Pass the same [interactionSource] you give to clickable (with indication = null).
 * [grow] is 1f for flat controls and 1.06f to 1.08f for controls on glass.
 */
fun Modifier.thumbPress(interactionSource: InteractionSource, height: Dp, grow: Float = 1f): Modifier = composed {
    val pressed by interactionSource.collectIsPressedAsState()
    var held by remember { mutableStateOf(false) }
    // A quick tap still plays the press: hold the pressed look a moment after release.
    LaunchedEffect(pressed) {
        if (pressed) held = true else { delay(120); held = false }
    }
    val corner by animateDpAsState(
        targetValue = if (held) ThumbMotion.pressCorner(height) else height / 2,
        animationSpec = if (held) ThumbMotion.fastSpatial() else ThumbMotion.spatial(),
        label = "thumbPressCorner",
    )
    val scale by animateFloatAsState(
        targetValue = if (held) grow else 1f,
        animationSpec = ThumbMotion.fastSpatial(),
        label = "thumbPressScale",
    )
    graphicsLayer {
        scaleX = scale
        scaleY = scale
        shape = RoundedCornerShape(corner.toPx())
        clip = true
    }
}
