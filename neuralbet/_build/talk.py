"""Talk to MTG, one on one (MTG, 27 Dec 2026: "each and every single page must have my WhatsApp link on the button ... easily visible, so that at any point they
can just connect with me, and based on the page they are connecting with me from, I want it to have a customized message ... I want them to connect with me directly").

ONE HEADLINE AND ONE BUTTON, NOTHING ELSE (MTG, the same day, on a chat card with a line, his title and three openers to tap: "It's too much ... Just one question, and the CTA
button just say ... chat with me on WhatsApp ... Just a link works. One question or one headline ... The rest on WhatsApp. That's all. Tone it down"). Never add to this card.
The button is two words, WhatsApp Me and a wave (MTG, the same day: "make the CTA text on the WhatsApp button shorter, punchier, and compelling").

MTG IS A MEMBER, NOT NEURAL BET'S SUPPORT (MTG, the same day: "I'm not a support guy for them. Just a member, just like everybody else ... a friendly, warm, welcoming,
motivational ... not technical questions at all. Not questions that might make someone think that I have that information"). So the headline and the hello are what one friendly
person says to another: never about how Neural Bet works, its money, its people or its results, never a promise, and nobody says that they have joined or should join.

The green button, the top bar, the bottom bar, the menu and the footer all carry the page's own hello; words() adds the page's name and address, so MTG sees where somebody is.
build.py stops when a page has no entry, when two pages share a headline or a hello, or when a link to the group is left on this site."""
import re, urllib.parse
NUM, SHOWN = '27721714626', '+27 72 171 4626'
TALK = {                                                                             # page: the headline, the hello that WhatsApp opens with
    'home': ('Feel Like A Chat?', 'I found your Neural Bet guide, and I\u2019d love to connect with you.'),
    'guide': ('Want Some Company While You Read?', 'I\u2019m looking around your guide, and I\u2019d like to get to know you.'),
    'what': ('First Time Hearing About This?', 'I\u2019ve just heard about Neural Bet for the first time, and I\u2019d like to chat.'),
    'how': ('Shall We Talk It Over Like Friends?', 'I\u2019ve been reading for a while, and I\u2019d love to talk it over like friends.'),
    'team': ('You\u2019ve Met Them. Want To Meet Me?', 'I\u2019ve read about the founders, and now I\u2019d like to meet you too.'),
    'app': ('Trying Something New Today?', 'I\u2019m trying something new, and I\u2019d like someone to share it with.'),
    'track': ('And How Was Your Day?', 'I\u2019m taking a short break. How has your day been?'),
    'money': ('Still Thinking It Over?', 'I\u2019m thinking things over, and I\u2019d like to talk to someone patient.'),
    'io': ('Taking It One Step At A Time?', 'I\u2019m taking it slowly today, and I just wanted to say hi.'),
    'split': ('Got An Idea To Share?', 'I like sharing ideas, so here I am. Shall we share a few?'),
    'results': ('Enough Numbers. Let\u2019s Talk About You.', 'Enough numbers for today. I\u2019d like to get to know the person behind this guide.'),
    'nums': ('Need A Break From The Numbers?', 'My head is full of numbers, so I\u2019m taking a break to say hi.'),
    'risk': ('Not Sure Yet? That\u2019s Perfectly Fine.', 'I\u2019m not sure yet, and I\u2019d like to talk to someone without any pressure.'),
    'terms': ('You Read All Of That? High Five!', 'I\u2019ve read the page about the terms, all of it. Now I\u2019d like to say hi.'),
    'legit': ('Want To Know Who Made This Guide?', 'I like to know who I\u2019m talking to, so I\u2019d like to get to know you first.'),
    'start': ('Just Looking, Or Still Deciding?', 'I\u2019ve been reading your guide, and I\u2019d like to talk to you, person to person.'),
    'sim': ('Had Fun Playing With It?', 'I\u2019ve been playing with your simulator, and I thought I\u2019d say hi.'),
    'ans': ('Enough Questions. How Are You?', 'I\u2019ve read enough answers for today. How are you?'),
    'b_what': ('New To All This? Welcome.', 'I\u2019m new to all of this, and I\u2019d like to say hi.'),
    'b_price': ('Did You Learn Something New Today?', 'I learned something new on your page today, and I wanted to tell you.'),
    'b_fees': ('Still Here? I Like Your Style.', 'I even read the page about the fees, so I think we\u2019d get along.'),
    'b_tool': ('Are You The Curious Type Too?', 'I like to try things for myself, and I\u2019d like to connect with someone who does too.'),
}
NAME = {'home': 'Home', 'guide': 'Dashboard', 'sim': 'Simulator', 'ans': 'Quick Answers', 'start': 'Get Started In 5 Steps', 'io': 'Deposits And Withdrawals', 'money': 'Where Your Money Goes', 'track': 'What You See Each Day', 'split': 'The Profit Split'}

def words(text, k, name, url): return f'Hi MTG \U0001F44B\n\n{text}\n\nI\u2019m writing from your guide, page \u201c{NAME.get(k, name)}\u201d:\nmtgtribe.com{url} \U0001F60A'
def message(k, name, url): return words(TALK[k][1], k, name, url)
def to(text): return f'https://wa.me/{NUM}?text=' + urllib.parse.quote(text, safe='')
def link(k, name, url): return to(message(k, name, url))
def said(html): return [urllib.parse.unquote(x) for x in re.findall(r'https://wa\.me/' + NUM + r'\?text=([^"\s]+)"', html)]

GLYPH = '<svg class="wg" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2.200a9.700 9.700 0 0 0-8.300 14.700L2.300 21.900l5.100-1.300A9.700 9.700 0 1 0 12 2.200zm0 1.900a7.800 7.800 0 1 1-4.100 14.500l-.35-.2-2.700.7.7-2.600-.23-.4A7.800 7.800 0 0 1 12 4.100zM8.800 7.700c-.2 0-.6.100-.8.400-.3.300-1.050 1-1.050 2.400s1.050 2.700 1.200 2.900c.1.200 2 3.200 5 4.350 2.400.95 2.900.75 3.450.7.600-.05 1.700-.7 1.950-1.350.2-.7.2-1.250.15-1.400-.1-.1-.25-.2-.6-.35l-1.800-.85c-.25-.1-.5-.15-.6.15l-.8 1.050c-.15.15-.35.2-.6.100-.8-.35-2.700-1.200-3.900-3.300-.2-.35 0-.5.150-.6l.55-.7c.15-.15.1-.4 0-.6l-.8-2c-.250-.6-.5-.6-.75-.6z"/></svg>'
A = 'target="_blank" rel="noopener"'
def card(k, wa, face):
    """The last thing before the button to the next page: MTG's face, one headline, one green button. A headline of two sentences breaks between them."""
    h = ' '.join(f'<span>{x}</span>' for x in re.split(r'(?<=[.?]) ', TALK[k][0]))
    return f'<section class="wac" id="ask-mtg" aria-label="Chat with MTG on WhatsApp">{face}<h2>{h}</h2><a class="btn wab" href="{wa}" {A}>{GLYPH}<span>WhatsApp Me <i aria-hidden="true">\U0001F44B</i></span></a></section>'
