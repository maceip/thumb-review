# Transition

How one screen replaces another. Five moves, each with one meaning. Tap a specimen to play it.

- **forward**: going deeper. The new screen slides in 32px from the trailing edge on `--spring-slow` while the old one fades back. Class `tb-enter-forward` on the arriving screen, `tb-exit-forward` on the leaving one.
- **back**: the reverse, and the release of a back swipe. `tb-enter-back`, `tb-exit-back`.
- **up**: a sheet or a task that sits on top. It rises from the bottom edge; what is behind dims and stays put. `tb-enter-up`, `tb-exit-up`.
- **fade**: switching between places of equal rank (tabs). A short fade through, no direction. `tb-enter-fade`, `tb-exit-fade`.
- **grow**: opening the thing you touched. The row or card grows into the screen. `tb-enter-grow`, `tb-exit-grow`.

Position and size ride a spatial spring; opacity rides an effect spring. Glass chrome does not move with the screens: the tab bar and composer stay where they are and the content changes under them.

With reduced motion on, every one of these becomes an instant swap.

You provide (for a specimen): `kind`, two children, `height`.
