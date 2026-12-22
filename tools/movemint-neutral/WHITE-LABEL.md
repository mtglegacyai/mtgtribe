# Next: take MTG's branding out of the client videos completely (MTG, 29 Nov 2026)

**Status: DONE, live 29 Nov 2026** (MTG: "Go!", then "Approved"). His line: "Hold MINT. Earn Tokenized Stocks." (his idea "Hold MNT earn
Tokenized Stock", with MINT, plural and a full stop). Built in the scratchpad folders `w1`, `w2` (copies of the neutral builds, `MTG_WHITE=1`);
the changes are in `white/`. Both videos passed the text scan (no MTG, no MNT) and speech to text.

## MTG's words (his message, 29 Nov 2026, as he sent it)

> Okay, thank you so much, Claude. But there's still my branding on the videos, like at the top left and other places. There is
> still MTG. Now, what I want you to do is on the template and on this on the Mr. Live website as well. I want you to edit all the
> videos such that where it says MTG, you replace that with the movement logo, and then just next to the logo where it says MTG,
> you replace that with movements ticker symbol, which I think it's MNT. Double check that and make sure that it's correct. And
> then where it says your digital architect, replace that with some compelling lines. I will double check what we can put there,
> but I think yeah, I will double check. So before you process this, just wait for me to double check and tell you exactly what we
> are going to put there instead of your digital architect. And then also my salutation and my closing. Remove my name. So for
> instance, in my salutation, just say hi, welcome to this video. In this video, I will show you blah blah blah blah, and then just
> continue that. And then towards the end of the video, before I say goodbye, any closing, I don't know what to call that, but just
> let me close by saying thank you for watching this video. If there is a video that comes after that one, I'll just say I'll see
> you in the next video without saying putting my signature there. Okay, maybe we can put my signature, maybe best regards, and then
> replace my entity logo with the movements logo there. You just do what you have to do to replace my branding completely, from the
> videos as well, and then put those videos on the template, and then replace the ones that are already on Mr. Live's website. In
> fact, I want to even change the website itself and put this on a domain, something like movementguide.com, so that it says, so
> that in future it will say movementguide.com/Mr. Live, for example. But we'll do that maybe if it is necessary, later on, if I see
> that more and more people are interested in getting their own copy, I will do that. Then we will have to come back and update
> Mr. Live's one as well, so that it would say movementguide.com/Mr. Live, and then we will notify him when we get there. Yeah, but
> for now, just save this transcript and then wait for me as to what can we put instead of saying your digital architect. What line
> can we put there? The line that is going to be compelling. You can also give me your suggestions as well, right? But don't process
> this for now. Just wait, and also give me your suggestions, because I know that you might actually come up with something that's
> more compelling than what I am going to come back with. Did you get that?

("movement" in the transcript is MoveMint; "movementguide.com" means a MoveMint guide domain.)

## Checked 29 Nov 2026

- **The ticker is MINT, not MNT.** DexScreener for contract 1PPQkxYy2wUvKkUXMnDkiDrqx5Hfp2nbDju11cvHeFW: symbol MINT, name MoveMint, on
  every pool (Meteora, Raydium). MNT is Mantle's ticker: never use it for MoveMint.
- **Domain idea, for later:** movemintguide.com had no DNS records at all (looks unregistered); movementguide.com is parked and for
  sale at a domain marketplace. When MTG moves client copies to a domain, Mr. Live's page moves too and he is told.

## Where MTG's branding still is (neutral Part 1 and Part 2)

On screen:
- the top-left badge on every scene: MTG disc, "MTG", "YOUR DIGITAL ARCHITECT" (`#top` in `stage/stage.html`);
- the greeting: big MTG disc, "Hi, my name is MTG", the name card (`#iph`, `#ihi`, `#iname`); the recap, next-video and outro discs (engine);
- the signature ending (`sig/mtg_ending.py`): the MTG disc in the IT PAYS TO PAY ATTENTION scene, "Crypto-Regards, MTG,
  Y O U R  D I G I T A L  A R C H I T E C T", "See you on the next one"; the end card's MTG disc, "Crypto-Regards, MTG",
  "YOUR DIGITAL ARCHITECT" and "Let's Get This Crypto! 💪".

In his voice (new V3 lines cost credits, ask MTG first):
- greeting P0, both parts: "Hi, my name is MTG, Your Digital Architect. Thank you for taking the time to watch this video.";
- sign-off, Part 1 P44 and Part 2 P42: "I'm MTG, Your Digital Architect. See you on the next one.";
- "for most of my tribe" (Part 1 P7, and the Part 2 card "A first for most of my tribe"): MTG kept it on 29 Nov 2026, but with his
  name gone it reads better as "for most people".

## The plan once MTG picks the line

- MTG disc -> the MoveMint logo (`mint/img/movemint-logo-*`), "MTG" -> **MINT**, "YOUR DIGITAL ARCHITECT" -> MTG's chosen line,
  everywhere above; the signature becomes "Best Regards," with the MoveMint logo (MTG: "maybe best regards, and then replace my
  entity logo with the movements logo there"); "Let's Get This Crypto!" leaves the client videos (it is MTG's slogan).
- New V3 lines (one request): greeting "Hi, and thank you for taking the time to watch this video." (Part 1 P1 already says
  "Welcome to MoveMint", Part 2 P1 "Welcome back"); Part 1 close "I'll see you in the next video."; Part 2 close (the last video)
  "Thank you for watching."; optionally "for most people" in place of "for most of my tribe".
- Re-render both, OCR and speech-to-text QA (no "MTG" anywhere), replace `mint/media/movemint-part1-neutral.mp4` and
  `-part2-neutral.mp4` (the sample page and every client page pick them up), private preview, MTG's OK, then live.
