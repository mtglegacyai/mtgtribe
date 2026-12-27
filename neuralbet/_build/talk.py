"""Talk to MTG, one on one (MTG, 27 Dec 2026: "each and every single page must have my WhatsApp link on the button ... easily visible, so that at any point they
can just connect with me, and based on the page they are connecting with me from, I want it to have a customized message ... I want them to connect with me directly";
later the same day, on the first cards: "not compelling, not good enough ... ask the most relevant question ... the most important questions ... more engaging, more
short bullet points").

So every page ends in a small chat. MTG asks the question that page leaves open (`ask`, with one `line` under it), and three short questions wait as the visitor's reply.
A tap on one opens WhatsApp with exactly that question, so MTG knows at once what somebody needs. The green button, the top bar, the bottom bar, the menu and the
footer carry the page's general message (`need`). link() adds the page's name and address (his rule of 16 Nov 2026: the exact page and what they need).
build.py stops when a page has no entry, when two buttons anywhere would send the same words, when a page carries another page's message, or when a link to the group
is left on this site. The rules for the words: a question a visitor would really ask, answered on the page or by MTG in one message; short enough for two lines on a
phone; no income promise, and nobody says here that they have joined. The pages about money add KEY."""
import re, urllib.parse
NUM, SHOWN = '27721714626', '+27 72 171 4626'
KEY = 'Never share your wallet key with anyone, not even with me.'; KEYS = ('app', 'money', 'io', 'start')
TALK = {                                                                             # page: ask, line, need, three replies
    'home': ('What Would You Ask Me If We Sat Together?', 'Don\u2019t guess. Ask me, and I\u2019ll answer you myself.', 'I would like to talk to you about Neural Bet. Do you have a few minutes for my questions?',
             ('Is Neural Bet right for someone like me?', 'What happens to my money after I send it?', 'Is $100 enough to begin?')),
    'guide': ('All These Pages, Or One Straight Answer?', 'Short on time? Tell me what matters most to you.', 'I would like to know where to begin with Neural Bet. Can you please guide me?',
              ('What should I read first?', 'Can you explain it to me in two minutes?', 'What do most people ask you first?')),
    'what': ('Could You Explain Neural Bet To A Friend?', 'Not yet? Then let\u2019s get you there, in simple words.', 'Can you please explain to me, in simple words, what Neural Bet is?',
             ('How can two tickets cost less than $1.00?', 'Where does the gain come from?', 'Is this betting, or something else?')),
    'how': ('At Which Step Did You Say, \u201cWait, What If?\u201d', 'That\u2019s the step to talk about. Which one was it?', 'I have a question about how Neural Bet works. Can you please walk me through it?',
            ('What if only one of the two tickets is bought?', 'How big must the gap be?', 'How do they know it is the same question?')),
    'team': ('What Would You Ask The Founders?', 'Give me your question. I\u2019ll tell you what is known, and what isn\u2019t.', 'I have a question about the founders of Neural Bet. Can you please help me?',
             ('Who are they, in plain words?', 'What did they do before Neural Bet?', 'How can I check their background myself?')),
    'app': ('Which Button Are You Afraid To Tap?', 'Ask me about it first. Tell me which screen you\u2019re on.', 'I need help finding my way around the Neural Bet app. Can you please help me?',
            ('Where do I see my money?', 'What does the Auto-deposit switch do?', 'How do I know I\u2019m in the right app?')),
    'track': ('What Would You Do If Today Was A Minus?', 'Losing trades happen. Let\u2019s read one together, calmly.', 'I have a question about what Neural Bet shows each day. Can you please help me read it?',
              ('What does one line tell me?', 'What does a minus do to my money?', 'How often should I look at it?')),
    'money': ('Who Holds Your Money After You Send It?', 'If you\u2019re not sure, ask me before you send anything.', 'I have a question about where my money goes with Neural Bet. Can you please explain it to me?',
              ('Is it still my money, or is it a loan?', 'Can I keep it in my own wallet first?', 'What if the company can\u2019t pay me back?')),
    'io': ('About To Send Money? Check With Me First.', 'Two minutes now can save you the whole transfer.', 'I need help with a deposit or a withdrawal on Neural Bet. Can you please guide me, step by step?',
           ('Which coin and network do I choose?', 'How long does a withdrawal take?', 'My transfer hasn\u2019t arrived. What now?')),
    'split': ('You Keep Half. Who Gets The Other Half?', 'Give me an amount, and I\u2019ll show you every slice.', 'I have a question about how a gain is shared on Neural Bet. Can you please show me an example?',
              ('How much of a $10 gain is mine?', 'Do I pay anything when there is no gain?', 'What happens when there is a loss?')),
    'results': ('What Would Make You Believe These Numbers?', 'Tell me. I\u2019ll show you what is proven, and what isn\u2019t yet.', 'I have a question about the results of Neural Bet. Can we talk about them?',
                ('Has anyone outside checked these results?', 'How bad was the worst day?', 'Can a whole month bring nothing?')),
    'nums': ('Which Number Made You Look Twice?', 'Send it to me, and I\u2019ll tell you where it comes from.', 'I have a question about one of the Neural Bet numbers. Can you please clear it up for me?',
             ('Is it $100, $200 or $3,000 to start?', 'Why do the videos and the guide differ?', 'Which number do I go by?')),
    'risk': ('What Amount Lets You Sleep Well At Night?', 'Let\u2019s talk about it before you decide anything.', 'I would like to talk about the risks of Neural Bet before I decide anything. Can you please help me?',
             ('How could I lose money here?', 'Can I lose all of it?', 'How do I start small and stay calm?')),
    'terms': ('Do You Read The Terms, Or Tap \u201cI Accept\u201d?', 'Show me the line that worries you. We\u2019ll read it together.', 'I have a question about the terms of Neural Bet. Can you please help me understand them?',
              ('What do I agree to with that one tap?', 'What does \u201cunsecured loan\u201d mean for me?', 'Which lines should I read twice?')),
    'legit': ('What\u2019s Your Hardest Question?', 'Ask me that one first. I\u2019ll tell you what I know, and what I don\u2019t.', 'I am still not sure if Neural Bet is legit, and I have some questions. Can we talk?',
              ('Is it real, or too good to be true?', 'What proof is still missing?', 'What have you seen with your own eyes?')),
    'start': ('Want Someone Beside You While You Do It?', 'One step at a time, one question at a time. I\u2019m here.', 'I have seen how a Neural Bet account is opened, and I would like to talk to you before I start. Can you please help me?',
              ('What must I have ready first?', 'What do I check before I tap \u201cI accept\u201d?', 'How do I test it with a small amount?')),
    'sim': ('Did That Number Make You Smile?', 'It\u2019s arithmetic, not a forecast. Let\u2019s talk about what is behind it.', 'I tried your Neural Bet simulator, and I have a question about my numbers. Can you please help me?',
            ('What if one month brings nothing?', 'Do I leave gains in, or take them out?', 'How much of this is realistic?')),
    'ans': ('Which Question Did You Not Find Here?', 'It may be the most important one. Ask me.', 'I have a question about Neural Bet that I did not find in your answers. Can you please help me?',
            ('Can I use it in my country?', 'What if I know nothing about crypto?', 'What if I change my mind later?')),
    'b_what': ('Does It Still Sound Like A Foreign Language?', 'We all started there. No question is too small.', 'I am new to prediction markets, and I have a question. Can you please help me?',
               ('What is a YES ticket, in plain words?', 'Who decides which answer is right?', 'Who is on the other side of my ticket?')),
    'b_price': ('What Does 48\u00a2 Tell You?', 'More than a price. Send me one, and we\u2019ll read it together.', 'I have a question about how to read the prices. Can you please help me?',
                ('Is 48\u00a2 the same as a 48% chance?', 'What makes a price go up or down?', 'Why do I pay more than the price I see?')),
    'b_fees': ('Can Two Small Fees Eat A Whole Gap?', 'Yes, they can. I\u2019ll show you where every cent goes.', 'I have a question about the fees of the exchanges. Can you please help me?',
               ('Which fee do people forget?', 'How big must the gap be after fees?', 'Can I pay less by waiting for my price?')),
    'b_tool': ('Is Your Gap Real, Or Does It Only Look Real?', 'Send me both prices, and we\u2019ll check them together.', 'I have a question about checking two prices with your calculator. Can you please help me?',
               ('Did I count both fees?', 'Are my two questions the same?', 'What if only one ticket is bought?')),
}
NAME = {'home': 'Home', 'guide': 'Dashboard', 'sim': 'Simulator', 'ans': 'Quick Answers', 'start': 'Get Started In 5 Steps', 'io': 'Deposits And Withdrawals', 'money': 'Where Your Money Goes', 'track': 'What You See Each Day', 'split': 'The Profit Split'}

def words(text, k, name, url): return f'Hi MTG \U0001F44B\n\n{text}\n\nI\u2019m on your Neural Bet guide, page \u201c{NAME.get(k, name)}\u201d:\nmtgtribe.com{url}\n\nThank you \U0001F60A'
def message(k, name, url): return words(TALK[k][2], k, name, url)
def questions(k, name, url): return [words('My question: ' + q, k, name, url) for q in TALK[k][3]]
def to(text): return f'https://wa.me/{NUM}?text=' + urllib.parse.quote(text, safe='')
def link(k, name, url): return to(message(k, name, url))
def said(html): return [urllib.parse.unquote(x) for x in re.findall(r'https://wa\.me/' + NUM + r'\?text=([^"\s]+)"', html)]

GLYPH = '<svg class="wg" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2.200a9.700 9.700 0 0 0-8.300 14.700L2.300 21.900l5.100-1.300A9.700 9.700 0 1 0 12 2.200zm0 1.900a7.800 7.800 0 1 1-4.100 14.500l-.35-.2-2.700.7.7-2.600-.23-.4A7.800 7.800 0 0 1 12 4.100zM8.800 7.700c-.2 0-.6.100-.8.400-.3.300-1.050 1-1.050 2.400s1.050 2.700 1.200 2.900c.1.200 2 3.200 5 4.350 2.400.95 2.900.75 3.450.7.600-.05 1.700-.7 1.950-1.350.2-.7.2-1.250.15-1.400-.1-.1-.25-.2-.6-.35l-1.800-.85c-.25-.1-.5-.15-.6.15l-.8 1.050c-.15.15-.35.2-.6.100-.8-.35-2.700-1.200-3.900-3.300-.2-.35 0-.5.150-.6l.55-.7c.15-.15.1-.4 0-.6l-.8-2c-.250-.6-.5-.6-.75-.6z"/></svg>'
SEND = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4.200 19.600 20.500 12 4.200 4.400v5.900l9.300 1.700-9.300 1.700z"/></svg>'
A = 'target="_blank" rel="noopener"'
def card(k, wa, face, name, url):
    """The chat of a page, always the last thing before the button to the next page and never folded away: MTG's face and his question on the left, three replies on
    the right (each one opens WhatsApp with that question), then the green button for everything else."""
    q, line, _, qs = TALK[k]; rp = ''.join(f'<li><a class="rp" href="{to(m)}" {A}><span>{x}</span><i>{SEND}</i></a></li>' for x, m in zip(qs, questions(k, name, url)))
    return (f'<section class="wac" id="ask-mtg" aria-label="Talk to MTG on WhatsApp">{face}<div class="say"><h2>{q}</h2><p>{line}</p></div><p class="tapq">Tap a question to send it on WhatsApp</p><ul class="rps">{rp}</ul>'
            f'<a class="btn wab" href="{wa}" {A}>{GLYPH}<span>Chat With MTG On WhatsApp</span></a>{f"<p class=wak>{KEY}</p>" if k in KEYS else ""}</section>')
