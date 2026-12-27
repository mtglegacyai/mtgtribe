"""Talk to MTG, one on one (MTG, 27 Dec 2026: "each and every single page must have my WhatsApp link on the button ... easily visible, so that at any point they
can just connect with me, and based on the page they are connecting with me from, I want it to have a customized message ... I want them to connect with me directly").

MTG IS A MEMBER, NOT NEURAL BET'S SUPPORT (MTG, the same day, on a version with questions such as "Which coin and network do I choose?": "those questions ... should be
directed to Neural Bet support. I'm not a support guy for them. Just a member, just like everybody else ... I may not have answers ... just a friendly, warm,
welcoming, motivational ... we can chill out ... not technical questions at all. Not questions that might make someone think that I have that information"). So:
  - every line is something one friendly person says to another: hello, how are you, take your time, I am here. It never asks or offers an answer about how Neural
    Bet works, its money, its people or its results, and it never makes MTG look like somebody who knows;
  - it never says that somebody has joined or should join, promises nothing, and presses nobody;
  - under his name stands "Just one of the members". On the pages where people get stuck (HELP) one small line names Neural Bet's own support, its only
    official contact by its own guide.
Every page ends in a small chat: a warm heading (`ask`), a line, and three short openers the visitor can tap; each opens WhatsApp with those words. The green button,
the top bar, the bottom bar, the menu and the footer carry the page's own hello (`need`). words() adds the page's name and address, so MTG sees where somebody is.
build.py stops when a page has no entry, when two buttons anywhere would send the same words, or when a link to the group is left on this site."""
import re, urllib.parse
NUM, SHOWN = '27721714626', '+27 72 171 4626'
WHO = 'Just one of the members'
HELP = ('app', 'money', 'io', 'start', 'ans')
SUP = 'For your account or a transfer, Neural Bet\u2019s own support is the right place: <a href="https://t.me/neuralbetsupport" target="_blank" rel="noopener">@neuralbetsupport</a> on Telegram. And never share your wallet key with anyone.'
TALK = {                                                                             # page: heading, line, hello, three openers
    'home': ('Hey, Good To Have You Here.', 'If you feel like chatting, my WhatsApp is open. Come and say hi.', 'I found your Neural Bet guide, and I\u2019d love to connect with you.',
             ('I just wanted to say hello', 'I\u2019m new here, and I\u2019d love to chat', 'I\u2019d love to hear your story')),
    'guide': ('Take Your Time. I\u2019m Around.', 'Read at your own pace, and message me when you\u2019d like some company.', 'I\u2019m looking around your guide, and I\u2019d like to get to know you.',
              ('I\u2019m still looking around, but hi', 'I\u2019d like some company while I read', 'Which page is your favourite?')),
    'what': ('First Time Hearing About This?', 'We all had a first day. Come and tell me about yours.', 'I\u2019ve just heard about Neural Bet for the first time, and I\u2019d like to chat.',
             ('This is all new to me', 'How did you first hear about it?', 'I\u2019m curious. Can we chat?')),
    'how': ('Did It Click, Or Not Yet?', 'Either way, you\u2019re doing great. Let\u2019s talk like friends.', 'I\u2019ve been reading for a while, and I\u2019d love to talk it over like friends.',
            ('It\u2019s starting to click for me', 'I had to read it twice', 'Can we talk like friends?')),
    'team': ('You\u2019ve Met Them. Now Meet Me.', 'I\u2019m MTG, and I love meeting new people.', 'I\u2019ve read about the founders, and now I\u2019d like to meet you too.',
             ('So, who is MTG?', 'Where in the world are you?', 'What do you love doing most?')),
    'app': ('Trying Something New Takes Courage.', 'And here you are. I\u2019d love to hear how it feels.', 'I\u2019m trying something new, and I\u2019d like someone to share it with.',
            ('I\u2019m trying something new today', 'I\u2019m not a tech person at all', 'Cheer me on, please')),
    'track': ('And How Was Your Day?', 'That\u2019s the one I\u2019d like to hear about.', 'I\u2019m taking a short break. How has your day been?',
              ('My day was good. How was yours?', 'I could use some motivation today', 'What keeps you going every day?')),
    'money': ('Big Decisions Deserve Good Company.', 'Sleep on it, and talk to people you trust. I\u2019m happy to listen too.', 'I\u2019m thinking things over, and I\u2019d like to talk to someone patient.',
              ('I\u2019m still thinking it over', 'I like to take my time', 'Can I think out loud with you?')),
    'io': ('No Rush. One Step At A Time.', 'Take a breath, take a break, and say hi if you feel like it.', 'I\u2019m taking it slowly today, and I just wanted to say hi.',
           ('I\u2019m taking it one step at a time', 'I\u2019m a little nervous, to be honest', 'A kind word would help right now')),
    'split': ('Good Things Are Better Shared.', 'Ideas, stories, a good laugh. What will you share with me?', 'I like sharing ideas, so here I am. Shall we share a few?',
              ('I have an idea I\u2019d like to share', 'I enjoy working with other people', 'Let\u2019s learn from each other')),
    'results': ('Enough Numbers. Let\u2019s Talk About You.', 'Where are you from, and what makes you smile? I\u2019d love to know.', 'Enough numbers for today. I\u2019d like to get to know the person behind this guide.',
                ('Let\u2019s talk about something else', 'Something good happened to me today', 'I\u2019d like to connect with you')),
    'nums': ('Head Full Of Numbers?', 'Mine too, sometimes. Take a break and come say hi.', 'My head is full of numbers, so I\u2019m taking a break to say hi.',
             ('I need a break from numbers', 'Numbers were never my thing', 'Let\u2019s just chat for a bit')),
    'risk': ('Not Sure Yet? That\u2019s Perfectly Fine.', 'No rush and no pressure here. If you\u2019d like to talk, I\u2019ll listen.', 'I\u2019m not sure yet, and I\u2019d like to talk to someone without any pressure.',
             ('I\u2019m not sure yet, and that\u2019s okay', 'I\u2019m on the fence', 'I just want to talk, no pressure')),
    'terms': ('That Was A Lot Of Reading. Well Done.', 'You\u2019re someone who pays attention. I\u2019d like to meet you.', 'I\u2019ve read the page about the terms, all of it. Now I\u2019d like to say hi.',
              ('I read it all. High five?', 'I always read before I decide', 'My eyes need a break. Let\u2019s chat')),
    'legit': ('Trust Takes Time. Let\u2019s Start With Hello.', 'I don\u2019t have every answer. But I\u2019m a real person, and I\u2019m here.', 'I like to know who I\u2019m talking to, so I\u2019d like to get to know you first.',
              ('I\u2019d like to know who you are first', 'I\u2019m careful, and I take my time', 'Are you a real person?')),
    'start': ('Wherever You Are, You\u2019re Not Alone.', 'Just looking, still deciding, or up for a chat: my door is open.', 'I\u2019ve been reading your guide, and I\u2019d like to talk to you, person to person.',
              ('I\u2019m just looking for now', 'I\u2019m still making up my mind', 'I\u2019d like to work on something with you')),
    'sim': ('Had Fun Playing With It?', 'It\u2019s only a calculator. The good conversations are on WhatsApp.', 'I\u2019ve been playing with your simulator, and I thought I\u2019d say hi.',
            ('I could play with this all day', 'Did you build this yourself?', 'I needed something fun today')),
    'ans': ('Enough Questions. How Are You?', 'Come over to WhatsApp, and let\u2019s have a normal chat.', 'I\u2019ve read enough answers for today. How are you?',
            ('I\u2019m good. How are you?', 'I\u2019d like to make a new friend', 'I like your guide. Thank you')),
    'b_what': ('New To All This? Welcome.', 'Everyone starts somewhere. I\u2019d love to hear where you are.', 'I\u2019m new to all of this, and I\u2019d like to say hi.',
               ('I\u2019m starting from zero', 'I learn best with other people', 'I\u2019m proud I got this far')),
    'b_price': ('You Learned Something New Today.', 'That\u2019s worth a smile. Come and tell me about it.', 'I learned something new on your page today, and I wanted to tell you.',
                ('I learned something new today', 'I love learning new things', 'What did you learn this week?')),
    'b_fees': ('Still Here? I Like Your Style.', 'You read the small print too. I think we\u2019d get along.', 'I even read the page about the fees, so I think we\u2019d get along.',
               ('I read the small print too', 'I like to do things properly', 'Let\u2019s connect')),
    'b_tool': ('Curious People Are Welcome Here.', 'You like to try things for yourself. So do I.', 'I like to try things for myself, and I\u2019d like to connect with someone who does too.',
               ('I\u2019m the curious type', 'I like to try things for myself', 'What are you curious about these days?')),
}
NAME = {'home': 'Home', 'guide': 'Dashboard', 'sim': 'Simulator', 'ans': 'Quick Answers', 'start': 'Get Started In 5 Steps', 'io': 'Deposits And Withdrawals', 'money': 'Where Your Money Goes', 'track': 'What You See Each Day', 'split': 'The Profit Split'}

def words(text, k, name, url): return f'Hi MTG \U0001F44B\n\n{text}\n\nI\u2019m writing from your guide, page \u201c{NAME.get(k, name)}\u201d:\nmtgtribe.com{url} \U0001F60A'
def message(k, name, url): return words(TALK[k][2], k, name, url)
def questions(k, name, url): return [words(q if q[-1] in '?.' else q + '.', k, name, url) for q in TALK[k][3]]
def to(text): return f'https://wa.me/{NUM}?text=' + urllib.parse.quote(text, safe='')
def link(k, name, url): return to(message(k, name, url))
def said(html): return [urllib.parse.unquote(x) for x in re.findall(r'https://wa\.me/' + NUM + r'\?text=([^"\s]+)"', html)]

GLYPH = '<svg class="wg" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2.200a9.700 9.700 0 0 0-8.300 14.700L2.300 21.900l5.100-1.300A9.700 9.700 0 1 0 12 2.200zm0 1.900a7.800 7.800 0 1 1-4.100 14.500l-.35-.2-2.700.7.7-2.600-.23-.4A7.800 7.800 0 0 1 12 4.100zM8.800 7.700c-.2 0-.6.100-.8.400-.3.300-1.050 1-1.050 2.400s1.050 2.700 1.200 2.900c.1.200 2 3.200 5 4.350 2.400.95 2.900.75 3.450.7.600-.05 1.700-.7 1.950-1.350.2-.7.2-1.250.15-1.400-.1-.1-.25-.2-.6-.35l-1.800-.85c-.25-.1-.5-.15-.6.15l-.8 1.050c-.15.15-.35.2-.6.100-.8-.35-2.700-1.200-3.900-3.300-.2-.35 0-.5.150-.6l.55-.7c.15-.15.1-.4 0-.6l-.8-2c-.250-.6-.5-.6-.75-.6z"/></svg>'
SEND = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4.200 19.600 20.500 12 4.200 4.400v5.900l9.300 1.700-9.300 1.700z"/></svg>'
A = 'target="_blank" rel="noopener"'
def card(k, wa, face, name, url):
    """The chat of a page, always the last thing before the button to the next page and never folded away: MTG's face, his name and his hello on the left, three openers
    on the right (each one opens WhatsApp with those words), then the green button."""
    q, line, _, qs = TALK[k]; rp = ''.join(f'<li><a class="rp" href="{to(m)}" {A}><span>{x}</span><i>{SEND}</i></a></li>' for x, m in zip(qs, questions(k, name, url)))
    return (f'<section class="wac" id="ask-mtg" aria-label="Chat with MTG on WhatsApp">{face}<div class="say"><p class="wn"><b>MTG \U0001F451</b> {WHO}</p><h2>{q}</h2><p>{line}</p></div><p class="tapq">Tap one to say hi on WhatsApp</p><ul class="rps">{rp}</ul>'
            f'<a class="btn wab" href="{wa}" {A}>{GLYPH}<span>Chat With MTG On WhatsApp</span></a>{f"<p class=wak>{SUP}</p>" if k in HELP else ""}</section>')
