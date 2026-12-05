"""PRENET explainer 1 (MTG, 4 Dec 2026): "Build Your Team Before The Opportunity Launches".
MTG: "create explainer videos for prenet ... one video that will explain a topic ... not longer than a minute ... 9:16 and 16:9 ...
use that avatar ... start from the basics ... position prenet ... strong call to actions ... mtgtribe.com/prenet at least twice ...
join my WhatsApp group ... both URLs ... fully visible ... towards the end." Facts from MTG's PRENET material only (tools/prenet/BACKOFFICE.md,
the guide): free sign-up, four structures (Matrix, Global Line, Unilevel, Binary), projects by opt-in only, the Global Line (everyone who
registers after you), 92,890 members on 3 Dec 2026 (so "close to one hundred thousand"), 228 countries. No money, no income (PRENET's rule).
"Prenet" is written that way in the voice text so V3 says it as a word (the weekly Canton video does the same)."""
PARAS = [
    ('hook', "What if you could build your team before the next big opportunity even launches?"),
    ('old', "Right now, every new company makes you start from zero. New team, same contacts, same doubts."),
    ('flip', "Prenet flips that. First the community, then the projects. One free sign-up places you in four team structures at once, and projects connect later, only if you choose."),
    ('seat', "Picture a stadium that opens before the first match is even announced. Your seat is free, and everyone who arrives after you sits behind you."),
    ('proof', "Close to one hundred thousand people have already taken their seat."),
    ('cta1', "Claim yours free, at MTG tribe dot com slash Prenet."),
    ('group', "And join my WhatsApp group at MTG tribe dot com slash group, for Prenet updates, Zoom trainings, and my other income streams."),
    ('cta2', "Your seat is waiting. MTG tribe dot com slash Prenet."),
]
TTS_TEXT = '\n\n'.join(t for _, t in PARAS)
if __name__ == '__main__':
    import sys
    assert '\u2014' not in TTS_TEXT and '\u2013' not in TTS_TEXT
    print(len(TTS_TEXT), 'characters,', len(TTS_TEXT.split()), 'words')
    if len(sys.argv) > 1: open(sys.argv[1], 'w').write(TTS_TEXT)
