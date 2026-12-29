# Button

The thing a screen is for. A pill, 48px tall. Pressed, it squares off to a rounded rectangle and springs back. There is no ripple.

- **primary** (ink fill): once per screen, at the bottom, inside thumb reach. Make it `block` when it stands alone.
- **secondary** (wash fill): everything else. On a tinted card it turns to a veil by itself.
- **ghost**: a text action beside a real button. **critical**: a destructive action, always with its word.
- **glass**: one floating control over media or content. It takes the glass material. On a tinted card use secondary, which turns to a veil.
- Sizes: `sm` 36px for inside cards (it still answers across 48px), `md` 48px, `lg` 56px, `xl` 72px for one round control. `icon-only` makes a circle; give it an `aria-label`.

You provide: the label (verb first, sentence case, two words if you can), `variant`, `size`, optional `icon` and `trailing-icon` (names from Icon).

Do not put two primary buttons on one screen. Do not write "Submit" or "OK": say what happens ("Send", "Create pull request").

Every button answers a tap. Stop, play, pause and mic swap icon and name. Others show what happened for two seconds: Send becomes Sent. Set the words with `done`; pass `onClick` to take over. Under OptionCards, give both the same `choice` and the button names the picked option.
