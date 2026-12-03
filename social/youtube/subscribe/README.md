# Like / Subscribe / bell pop-up (YouTube only)

Paul, 30 Nov 2026: every new YouTube video gets it, near the beginning (not everyone watches to the end), icons only, no voice.

- `sub.html` + `shoot.cjs`: draws the animated badge (4.2 s, 30 fps) into `fr/` as transparent PNGs.
- `add_sub.sh in.mp4 out.mp4 short|long [start]`: overlays it. Shorts (1080x1920): starts 1.5 s, under the main card (x 100, y 1500), clear of YouTube's right-hand buttons and bottom title. Long (1920x1080): starts 2 s, bottom right (x 1225, y 830, 75% size).
- Not for TikTok ("Follow", not "Subscribe"), Facebook or Instagram.
