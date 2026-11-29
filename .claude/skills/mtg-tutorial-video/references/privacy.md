# Privacy: hide everything personal in every frame

Tools: `tools/tutorial-redact/` (README there). Personal words (names, his own emails, phone and ID fragments) live in
`~/.tutorial-private-patterns.tsv`, never in the repository; recreate it in a new session from what is visible in the
recording, one `category<TAB>regex` line each.

Per clip (30 fps): timer bubble painted out; keyboard suggestion and autofill strip blanked; the focused field covered while
he types (label: First name, Last name, Your email, Your password, Your number); banded OCR in two modes plus an inverted
pass, covers carried along the measured scroll; labelled pills ("Your email", "Your ID", "Hidden" for the referrer).
Cut entirely: app switchers, home screens, inboxes, other apps, balances, camera screens.
Afterwards: OCR every second frame of the finished video (window crop, normal and inverted, two modes) for the private
patterns plus generic rules, and look at contact sheets. Zero flags before MTG sees it.

Since 29 Nov 2026 (ClickBaitPays round 4): **his own numbers show** (balances, campaigns, clicks, earnings, amounts he sends);
other members' usernames, ads, pages and links, and his username, referral link, password, email and PIN stay hidden, and no
line or chip may say a number is hidden when it shows. **Time-window covers start and end on measured frames:** extract the
raw recording at its own frame rate around every page change and set each cover's edges from the last frame of one page and the
first frame of the next, with a frame of overlap, never from a rounded second (Tutorial 3 showed other members' ad titles for
0.25 s and an advertiser's logo for 2 frames because three covers ended a fraction too early). Give the final OCR scan the
words of the other members' ads that appear in the recording, so a slip is caught by name.
