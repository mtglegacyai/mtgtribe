"""Talk to MTG, one on one (MTG, 27 Dec 2026: "each and every single page must have my WhatsApp link on the button ... easily visible, so that at any point they
can just connect with me, and based on the page they are connecting with me from, I want it to have a customized message ... remove the MTG tribe WhatsApp link. I
want them to connect with me directly").

One entry a page: the card's question, the line under it, and what the visitor asks for in the ready message. The page's name and address are added by link(), so MTG
sees at once where somebody comes from (his rule of 16 Nov 2026: the exact page and what they need, never a vague message). build.py stops when a page has no entry,
when two pages would send the same message, when a WhatsApp link carries another page's message, or when a link to the group is left anywhere on this site.
The words never say that somebody has joined or wants to join: they ask. Never a wallet key: the pages about money say so."""
import re, urllib.parse
NUM, SHOWN = '27721714626', '+27 72 171 4626'
KEY = 'And never share your wallet key, not even with me.'
TALK = {
    'home': ('Talk To Me Directly', 'Tell me what brought you here. I answer you myself.', 'I would like to know more about Neural Bet. Can we talk?'),
    'guide': ('Not Sure Where To Begin?', 'Send me a message, and I\u2019ll point you to the right page.', 'I would like to know where to begin with Neural Bet. Can you please guide me?'),
    'what': ('Want It Explained One On One?', 'Ask me anything about it. I answer you myself.', 'Can you please explain to me, in simple words, what Neural Bet is?'),
    'how': ('Want Me To Walk You Through It?', 'Tell me which step you would like to see again.', 'I have a question about how Neural Bet works. Can you please walk me through it?'),
    'team': ('Questions About The Founders?', 'Ask me what is known about the people behind it.', 'I have a question about the founders of Neural Bet. Can you please help me?'),
    'app': ('Can\u2019t Find A Button In The App?', f'Tell me which screen you are on. {KEY}', 'I need help finding my way around the Neural Bet app. Can you please help me?'),
    'track': ('Not Sure What A Line Means?', 'Send me a message, and we\u2019ll read it together.', 'I have a question about what Neural Bet shows each day. Can you please help me read it?'),
    'money': ('Want To Know Where Your Money Sits?', 'Ask me about the wallet, the switch or the loan.', 'I have a question about where my money goes with Neural Bet. Can you please explain it to me?'),
    'io': ('Stuck On A Deposit Or A Withdrawal?', f'Message me before you tap. {KEY}', 'I need help with a deposit or a withdrawal on Neural Bet. Can you please guide me, step by step?'),
    'split': ('Want To See It With Your Own Amount?', 'Give me an amount, and I\u2019ll show you how a gain is shared.', 'I have a question about how a gain is shared on Neural Bet. Can you please show me an example?'),
    'results': ('Questions About These Results?', 'Ask me what is shown, and what is still unproven.', 'I have a question about the results of Neural Bet. Can we talk about them?'),
    'nums': ('Which Number Are You Unsure About?', 'Tell me the number, and I\u2019ll tell you where it comes from.', 'I have a question about one of the Neural Bet numbers. Can you please clear it up for me?'),
    'risk': ('Want To Talk The Risks Through?', 'Let\u2019s talk before you decide anything.', 'I would like to talk about the risks of Neural Bet before I decide anything. Can you please help me?'),
    'terms': ('Is A Line In The Terms Unclear?', 'Tell me which one, and we\u2019ll read it together.', 'I have a question about the terms of Neural Bet. Can you please help me understand them?'),
    'legit': ('Still Not Sure About It?', 'Good. Ask me the hard questions, one on one.', 'I am still not sure if Neural Bet is legit, and I have some questions. Can we talk?'),
    'start': ('Thinking About Starting?', f'Let\u2019s talk first, one on one. Ask before you tap. {KEY}', 'I have seen how a Neural Bet account is opened, and I would like to talk to you before I start. Can you please help me?'),
    'sim': ('Want To Go Through Your Numbers?', 'Tell me what you tried here, and we\u2019ll look at it together.', 'I tried your Neural Bet simulator, and I have a question about my numbers. Can you please help me?'),
    'ans': ('Didn\u2019t Find Your Question?', 'Ask me directly. I answer you myself.', 'I have a question about Neural Bet that I did not find in your answers. Can you please help me?'),
    'b_what': ('New To All Of This?', 'We all start somewhere. Ask me, even the small questions.', 'I am new to prediction markets, and I have a question. Can you please help me?'),
    'b_price': ('Is A Price Still Confusing?', 'Send me the price you see, and we\u2019ll read it together.', 'I have a question about how to read the prices. Can you please help me?'),
    'b_fees': ('Questions About The Fees?', 'Ask me, and we\u2019ll add them up together.', 'I have a question about the fees of the exchanges. Can you please help me?'),
    'b_tool': ('Want Help With Your Two Prices?', 'Send me the two prices, and we\u2019ll check them together.', 'I have a question about checking two prices with your calculator. Can you please help me?'),
}
NAME = {'home': 'Home', 'guide': 'Dashboard', 'sim': 'Simulator', 'ans': 'Quick Answers', 'start': 'Get Started In 5 Steps', 'io': 'Deposits And Withdrawals', 'money': 'Where Your Money Goes', 'track': 'What You See Each Day', 'split': 'The Profit Split'}

def message(k, name, url): return f'Hi MTG,\n\nI\u2019m on your Neural Bet guide, page \u201c{NAME.get(k, name)}\u201d (mtgtribe.com{url}).\n\n{TALK[k][2]}\n\nThank you \U0001F60A'
def link(k, name, url): return f'https://wa.me/{NUM}?text=' + urllib.parse.quote(message(k, name, url), safe='')
def said(html): return [urllib.parse.unquote(x) for x in re.findall(r'https://wa\.me/' + NUM + r'\?text=([^"\s]+)"', html)]

GLYPH = '<svg class="wg" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2.200a9.700 9.700 0 0 0-8.300 14.700L2.300 21.900l5.100-1.300A9.700 9.700 0 1 0 12 2.200zm0 1.900a7.800 7.800 0 1 1-4.100 14.500l-.35-.2-2.700.7.7-2.600-.23-.4A7.800 7.800 0 0 1 12 4.100zM8.800 7.700c-.2 0-.6.100-.8.400-.3.300-1.050 1-1.050 2.400s1.050 2.700 1.200 2.900c.1.200 2 3.200 5 4.350 2.400.95 2.900.75 3.450.7.600-.05 1.700-.7 1.950-1.350.2-.7.2-1.250.15-1.400-.1-.1-.25-.2-.6-.35l-1.800-.85c-.25-.1-.5-.15-.6.15l-.8 1.050c-.15.15-.35.2-.6.100-.8-.35-2.700-1.200-3.900-3.300-.2-.35 0-.5.150-.6l.55-.7c.15-.15.1-.4 0-.6l-.8-2c-.250-.6-.5-.6-.75-.6z"/></svg>'
A = 'target="_blank" rel="noopener"'
def card(k, wa, face):
    """The card of a page: MTG's face, his question, the green button. Never folded away, always the last thing before the button to the next page."""
    q, line, _ = TALK[k]
    return f'<section class="wac" id="ask-mtg" aria-label="Talk to MTG">{face}<div><h2>{q}</h2><p>{line}</p></div><a class="btn wab" href="{wa}" {A}>{GLYPH}<span>Chat With MTG On WhatsApp</span></a></section>'
