# Motion and phone feel: pages and apps that respond like a real app

Use on every page, guide, dashboard, calculator, course app and back-office tour that has buttons, menus, tabs, drawers,
cards or any animation, and on everything built for a phone (which is everything MTG builds). Read it with
`design-review.md`, before the private preview goes to MTG.

Sources: Emil Kowalski's skills (MIT, `emilkowalski/skills` at 8191efe, 10 Dec 2026; emil-design-eng, animate,
review-animations and its STANDARDS.md, remove-animations, mobile-native, break-ui, fix-layout-shift, interrupt-ui),
plus the page-level motion budget of Taste Skill (MIT, `Leonxlnx/taste-skill` at 952435f, tasteskill 2.5.1, its
motion.md and moments.md), where both agree. Adapted for MTG, in our words.

MTG's approved motion always stays: the play button's pulse and rings, the gold glow on the one focal point, the
ticker on mtgtribe.com, the 3D sections he signed off. These rules decide new motion and fix motion that feels wrong.

## 1. Should it move at all?

Ask how often the visitor sees it. The more often, the less it should move.

| How often | Decision | MTG examples |
|---|---|---|
| Many times a visit (menu items, tabs in a dashboard, calculator inputs, list rows) | No animation, or almost none | Bottom menu on /bw, calculator fields |
| Several times a visit (hover on cards, opening an FAQ answer) | Small and fast | FAQ accordions, guide cards |
| Now and then (menus, drawers, pop-up panels, toasts) | Normal animation | Side menu, "copied" message |
| Once or rarely (first visit, a success screen, a finished lesson) | Room for delight | Course lesson complete, sign-up done |

Every animation must answer "why does this move?" with one of: **feedback** (the button heard the tap), **where it came
from** (a menu slides from the button that opened it), **state** (copied, saved, loading), **explanation** (a diagram
that shows how a matrix fills), or **avoiding a jarring jump** (a panel that would otherwise pop in). "It looks cool"
is not a reason on anything seen often. Numbers the visitor reads (prices, balances, calculator results) only animate
when the value really changes, never again on every load.

## 2. The page's motion budget (Emil and Taste agree)

1. **One entrance on load, once:** the hero headline, then its line and button, the picture settling. About a second,
   then it stands still.
2. **One memorable moment** in a section of its own (two on a long page): the thing a visitor remembers, tied to the
   message (a coin chart drawing itself, a step list lighting up as you read, a before and after). Never three.
3. **The hover and press layer** on every link, button and linked card (section 4).

Nothing else moves. **No fade-in or rise on every section as you scroll**: both sources call it the top sign of an
agent-made page, and it holds content back from people who scroll fast. No parallax on text, no scroll-jacking, no
smooth-scroll library. Every page must read fully with motion off and with no script.

## 3. Easing and speed (the numbers)

Easing is how motion speeds up and slows down. Use these three curves as CSS variables, never the browser's weak
defaults, and **never `ease-in` on interface motion** (it starts slow, exactly when the eye is watching):

```css
:root {
  --ease-out: cubic-bezier(0.23, 1, 0.32, 1);      /* things appearing, leaving, buttons: the default */
  --ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);  /* something moving from one place to another on screen */
  --ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);   /* side menus and bottom sheets, like an iPhone */
}
```

Hover colour changes use plain `ease`; constant motion (ticker, progress bar) uses `linear`.

| Element | Duration |
|---|---|
| Button press | 100 to 160 ms |
| Tooltips, small pop-ups | 125 to 200 ms |
| Dropdowns | 150 to 250 ms |
| Side menus, drawers, modals | 200 to 500 ms |
| Explainer animation, the page's one moment | Longer is fine |

Interface motion stays under 300 ms; menus, drawers and toasts are the only exceptions. Fast feels like quality: a 180 ms
menu feels better made than a 400 ms one, and a quick spinner makes loading feel shorter.

## 4. Small details that make it feel built by a pro

- **Buttons press:** `transform: scale(0.97)` on `:active` with `transition: transform 160ms var(--ease-out)`. Every
  pressable thing, including cards that are links.
- **Hover is small** (numbers from Taste Skill): a linked card lifts 2px, a photo zooms 1.02 to 1.03 inside its frame,
  underlines draw in. No tilt, no carousels that move by themselves, no tabs that switch on a timer.
- **Nothing appears from nothing:** never `scale(0)`. Start at `scale(0.95)` with `opacity: 0`.
- **Menus grow from their button:** set `transform-origin` to the button's side. Centred modals stay centred.
- **Can be interrupted:** use CSS transitions, not keyframe animations, for anything tapped often (a toggle, a menu), so a
  second tap reverses smoothly instead of jumping. Test: tap it twice fast, it must never jump or restart.
- **Entry without JavaScript:** `@starting-style { opacity: 0; transform: translateY(8px); }` on the element.
- **Lists that arrive together** stagger by 30 to 80 ms between items, never more, and never block tapping.
- **Fast out, careful in:** closing and releasing are quick; only deliberate holds (hold to confirm) are slow.
- **Smooth on cheap phones:** animate only `transform` and `opacity` (plus `clip-path` for reveals). Never animate
  width, height, top, left, margin or padding: they make low-end Android phones stutter.
- **Reduced motion means gentler, not nothing:** under `prefers-reduced-motion: reduce` remove movement and scaling but
  keep short fades and colour changes that help understanding.

## 5. Phone feel: stop it feeling like "a website on a phone"

Most "it feels cheap on my phone" problems are these one-line fixes, not animation. Check every page and app.

| What the visitor sees | Fix |
|---|---|
| A button stays "hovered" (bigger, glowing) after a tap | Put every hover style inside `@media (hover: hover) and (pointer: fine)` |
| A grey or blue flash when tapping | `-webkit-tap-highlight-color: transparent` on links and buttons, with a real pressed style instead |
| The page height is wrong, or the bottom menu hides behind the browser bar | `100svh` for a hero, `100dvh` for an app screen, not `100vh` |
| The page zooms in when tapping a form field | Form text at least 16px. **Never** turn off zoom (`user-scalable=no` blocks people who need it) |
| Taps feel slow | `touch-action: manipulation` on buttons, and show the pressed state on touch down |
| Content under the notch or the home bar | `viewport-fit=cover` in the viewport tag and `env(safe-area-inset-*)` padding, mainly on the bottom menu |
| Long-press selects button text | `user-select: none` on buttons only, never on text people may copy (wallet addresses, links) |
| Pulling down reloads or bounces an app screen | `overscroll-behavior: none` on app screens (course app, calculators), not on long reading pages |
| The browser bar colour does not match the page | `<meta name="theme-color">` with the page's top colour, for light and dark |

Desktop phone preview in Chrome does not show these problems. Check on a real Android phone (MTG's main audience) at
normal and larger text size, as our no-sideways-scroll rule already asks.

## 6. Break it before MTG sees it

- **Worst-case data** (Emil's break-ui): a very long name ("Nomvula Thandiwe Mkhize-Dlamini"), a one-letter name, a huge
  number (R1 000 000.00, 0.00000001 BTC), zero, an empty list, a long button label in a translation. Nothing may overflow,
  overlap or cut off.
- **Nothing jumps while loading** (Emil's fix-layout-shift): images and videos carry width and height (or
  `aspect-ratio`), fonts load with a size-matched fallback, and late banners or embeds reserve their space. Check at
  phone and desktop width on a slow connection.
- **Interrupt everything:** open and close each menu, accordion and drawer quickly and halfway; nothing may get stuck.

## 7. Words MTG can use to steer

| Say | It means |
|---|---|
| **animate** (this part) | Add motion that has a purpose, with the right curve and speed |
| **review the motion** | A strict check of every animation on the page against this file |
| **find motion** | Look for places where motion would help understanding, and say where it would not |
| **remove motion** | Cut or calm motion that slows the page down (the opposite of "find") |
| **make it feel native** | Run the phone-feel table on the page or app |
| **break it** | Try worst-case data and quick taps, report what broke |
| **stop the jumping** | Find and fix layout shift while the page loads |

## Not taken, and why

- Emil's React, Framer Motion, React Native and Swift recipes (animate-expo, gestures, write-swift, ask-sonner,
  pick-ui-library): MTG's sites are static HTML and CSS. The principles above carry over; the library code does not.
- "Never animate keyboard actions": still true, but MTG's visitors are on phones, so it rarely applies.
- Taste Skill's dealing scripts and finish gate, which pick the page's moment and hero by script and run a checker after
  every reply: we choose by the page's message and MTG's brief instead.
- Taste Skill's "loops, counts and shader effects only on tech pages": MTG's crypto pages count as tech, and his
  approved glows and pulses stay as signed off.
