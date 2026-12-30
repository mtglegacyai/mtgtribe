"""The top of every page: the heading (the part in <em> gets the colours), one lead, the steps that run beside the moving scene, and one calm note. The scenes are in
src/stage.js, one per key, and each step here is one part of that scene: same number, same order (build.py stops when they differ). Words: ours, facts from neural.py's sources.
TONE (MTG, 27 Dec 2026, his facelift recording): "anything that sounds like intimidating or negative or doubting ... that language, I don't want it ... re-write this in a way that is
compelling, but not scaring away my visitors". So: calm, warm and true. The material facts stay, each said once and plainly where it belongs: it is an unsecured loan and you can
lose what you lend (risk, terms), the results are Neural Bet's own figures (results), no audit and no licence yet (legit, terms). Never a warning tone, never a doubt as decoration."""
TOPIC = {
 'what': ('What Is <em>Neural Bet?</em>', 'A service inside Telegram. As its team explains it, a robot buys YES and NO on one question for less than $1.00 together. You lend the money, and half of every gain is yours.', [
    ('YES On Polymarket', 'A YES ticket for 48\u00a2. It pays $1.00 if Bitcoin rises, and $0 if it falls.'),
    ('NO On Kalshi', 'A NO ticket for 49\u00a2, on the same question. It pays $1.00 if Bitcoin falls.'),
    ('The Gap', '48\u00a2 + 49\u00a2 = 97\u00a2. When both exchanges give the same answer, one of the two pays $1.00. The 3\u00a2 in between covers the exchanges\u2019 fees first, and what is left is the gain.'),
    ('You Lend, You Share', 'You don\u2019t trade. You lend digital dollars to its company, from $100, and half of every gain is yours. It is a loan, so start with an amount you can leave there.')],
    'An independent guide, not Neural Bet\u2019s website. The prices are the example from its own guide.'),
 'how': ('How Does <em>Neural Bet Work?</em>', 'One loop that runs all day: five steps, from two prices to one line in your list.', [
    ('Watch', 'The engine reads the prices on both exchanges, question by question.'),
    ('Match', 'The same question, the same deadline and the same rules on both sides. If one of them differs, it isn\u2019t a pair.'),
    ('Compute', 'It adds up both prices and the fees. The gap must reach 3%, says its guide. Too small? It waits for the next one.'),
    ('Buy Both', 'Both orders go out together, so that no ticket is left alone.'),
    ('Report', 'The trade appears in your app, line by line.')],
    'This is how Neural Bet describes its own method. <a href="{rec}">See what we could check ourselves</a>.'),
 'team': ('Who Is Behind <em>Neural Bet?</em>', 'Two co-founders: Pierre Lavarague from the product side of crypto, and Lucas Caporgno from the markets side.', [
    ('Pierre Lavarague', 'The product side. The team lists three years at Trust Wallet, then Bitpanda, and advisory work for Kiln and Mobula.'),
    ('Lucas Caporgno', 'The markets side. The team presents Lucas as a fund manager who oversees $90 million, and an expert in prediction markets.'),
    ('Together', 'One knows how to build a crypto app that people use every day. The other knows what trading on real markets asks for. That is how its guide puts it.')],
    'Photos and backgrounds as presented by the team, in its own guide.'),
 'app': ('How Does <em>The App Work?</em>', 'It opens inside Telegram: nothing to download, no new password. You open it, you fund it, you follow it.', [
    ('You Open It', 'On the way home, in a queue, on the sofa. Tap <b>Open Dashboard</b> in the Telegram chat, and the app fills your screen.'),
    ('You Fund It', 'Tap <b>Receive</b>, copy your address, and send digital dollars from your exchange. While the Auto-deposit switch is green, what arrives is lent at once. Tap it to grey, and it waits for you.'),
    ('You Follow It', 'Every trade is a line with its result, gains and small losses alike, so you can follow along day by day.')],
    'The amounts are sample data, not a forecast.'),
 'track': ('What Will You See <em>Each Day?</em>', 'Every trade becomes a line, and the app adds the lines up by day, week and month.', [
    ('The Curve', 'Your gains so far. It climbs when trades gain, and dips when they don\u2019t.'),
    ('Each Line', 'One trade: the question, the time, and the result in dollars. A loss stays in the list, with its minus sign.'),
    ('The Count', 'How many trades, how many gained, how many lost. It counts trades, not dollars.'),
    ('The Scale', 'On $100 lent, one trade moves cents, up or down. A day is all of them added together.')],
    'A sample day, drawn by us, not a forecast. In the app, the list comes from Neural Bet itself, and it isn\u2019t live.'),
 'money': ('Where Does <em>Your Money Go?</em>', 'First into your own Neural Wallet. Then, as a loan, to the company behind Neural Bet. One switch decides when.', [
    ('Your Wallet', 'Digital dollars land in your Neural Wallet. Only you hold its key, so only you can send them.'),
    ('The Switch', 'It is called Auto-deposit, and it is on from the start. On: what arrives is lent at once. Off: it waits in your wallet, for you.'),
    ('The Loan', 'The money moves through ULENDY, a lending program, to Neural Yield LLC. From then on the company holds it, and owes it to you.'),
    ('The Way Back', 'You ask for a withdrawal, and the terms of your loan say when it is paid.')],
    'It is an unsecured loan, so being paid back rests on the company. <a href="{terms_u}">See the terms in plain words</a>.'),
 'io': ('How Do <em>Deposits And Withdrawals Work?</em>', 'You start from <b>$100</b> in digital dollars, or <b>$200</b> by bank card. You withdraw from <b>$5</b>, with no exit fee.', [
    ('Deposit', 'Choose the coin and the network in the app, for example USDT on <b>BNB Chain</b>, new since December. Copy your address, and send from your exchange. The same coin and the same network on both sides, every time.'),
    ('Follow It', 'Each transfer has a hash, a long code that works like a tracking number. Paste it into the network\u2019s explorer, here BscScan, and you see it arrive.'),
    ('Withdraw', 'You ask, it is approved, and it lands in your Neural Wallet. Members say it usually takes minutes, and the videos say 48 hours at most. The terms of your loan set the timing.')],
    'Paid by card? Then withdrawals open after 30 days.'),
 'split': ('Who Gets <em>The Gain?</em>', 'Half of each gain is yours, after fees. The other half is Neural Bet\u2019s, and most of that goes to the people who bring in others.', [
    ('You: 50%', 'Half of every gain, after the exchanges\u2019 fees. No gain, no charge.'),
    ('Introducers: 35%', 'Shared over up to 10 levels. It comes out of gains, never out of a deposit.'),
    ('The Company: 15%', 'The part Neural Bet keeps for itself.')],
    'No gain, no charge. The split is for gains only, and a losing round comes off the loan.'),
 'results': ('What Do <em>The Results Show?</em>', 'Neural Bet publishes every day since 11 March 2026. Here they are, all {days} of them, one bar for each day.', [
    ('{up} Days Up', 'Each bar is one day, exactly as its website shows it. The tallest is 1.3%.'),
    ('Month By Month', 'The same days, in months: from {lo}% to {hi}%. The calls speak of 13% to 20%, and it changes every month.'),
    ('{dn} Days Down', 'It publishes its losing days too, right next to the others. These are the company\u2019s own figures, and there is no independent audit yet.')],
    'Read on {read}, with December still running. Past months don\u2019t promise the next ones.'),
 'nums': ('Every Number, <em>Checked</em>', 'Two hours of its videos and calls, and all of its documents, brought down to the numbers you need.', [
    ('The Smallest Start', '<b>$100</b> with crypto, <b>$200</b> by card. Members start with $100. Seen $3,000 in its guide or FAQ? Those pages haven\u2019t been updated yet.'),
    ('A Withdrawal', 'Usually minutes, say members, and 48 hours at most, say the videos. The Market Terms of your loan set the timing.'),
    ('A Month', '13% to 20%, say the calls. It changes every month, it is not guaranteed, and it can also be zero.')],
    'Numbers change, so your own app always has the latest ones.'),
 'risk': ('What Are <em>The Risks?</em>', 'Everything that puts money to work carries some risk, and this is no different. Here are four real ones in plain words, and what Neural Bet says it does about each.', [
    ('Two Judges, Two Answers', 'Each exchange has its own source for the answer. Now and then they can disagree, and a pair can lose. Neural Bet says it only pairs questions with the same rules and deadline.'),
    ('One Side Sells Out', 'YES is bought, and NO is gone. Neural Bet says both orders go out together, and a ticket left alone is sold back at once, sometimes at a small loss.'),
    ('The Price Moves First', 'NO was 49\u00a2 a moment ago, and now it is 53\u00a2, so the pair costs too much. Neural Bet says it acts within 92 thousandths of a second to be there first.'),
    ('It Is A Loan', 'Once it is lent, the company holds the money and pays you back. There is no collateral behind it, so you could lose what you lend. Start with an amount you can leave there.')],
    'Neural Bet names its risks in its own documents too.'),
 'terms': ('What Do <em>The Terms Say?</em>', 'One tap accepts them, so here they are in plain words, from {terms}.', [
    ('An Unsecured Loan', 'You are the lender, and the company borrows. Unsecured means that there is no collateral behind it. That is article 4.'),
    ('What Is At Stake', 'Up to all of the money you lend, and a loss the company declares can lower your balance. So choose an amount that feels comfortable.'),
    ('Auto-Deposit', 'On from the start, and one tap turns it off. Loans already made carry on. That is article 10.'),
    ('One Tap', '\u201cI accept.\u201d Read the ten lines below, then the Market Terms inside the app, and the choice is yours.')],
    ''),
 'legit': ('Is Neural Bet <em>Legit?</em>', 'Here is what we could check ourselves so far. <b>Members have been paid.</b> The company is named, and it publishes its losing days and its risks. An independent audit and a licence are not there yet.', [
    ('Checked: Yes', 'It publishes its losing days, and its risks are written in plain words.'),
    ('Checked: Partly', 'Some of its trades, and withdrawals that members received, are on the public record. The rest is Neural Bet\u2019s own word so far.'),
    ('Not There Yet', 'An independent audit, says its own FAQ, and a financial licence, say its terms.')],
    'We keep this page up to date as new facts come in.'),
 'start': ('Get Started In <em>5 Steps</em>', 'This is how a Neural Bet account is opened, one easy step at a time.', [
    ('The Link', 'Neural Bet is joined by invitation. The link comes from the person who told you about it, and it opens the app\u2019s chat in Telegram.'),
    ('Start', 'Telegram shows what the bot does. Tap <b>Start</b>.'),
    ('Read, Then Accept', 'This is where you agree to the loan. Read <a href="{terms_u}">the ten lines that matter</a> first, and then the choice is yours.'),
    ('Open The App', 'Tap <b>Open Dashboard</b>. Choose where you want the Auto-deposit switch, and copy your wallet key onto paper.'),
    ('Deposit', 'From $100 with crypto, or $200 by card. Send a small amount first, watch it arrive, then send the rest.')],
    'Want to talk first? MTG is one message away, right below.'),
 'b_what': ('What Is A <em>Prediction Market?</em>', 'A place where people buy and sell YES and NO tickets on a question. The right ticket pays $1.00, and the other one pays $0.', [
    ('One Question', 'Will it rain in Johannesburg tomorrow? It ends in YES or NO, and nothing in between.'),
    ('Two Tickets', 'YES costs 62\u00a2 and NO costs 39\u00a2. Each one pays $1.00 if it is right, and $0 if it isn\u2019t.'),
    ('The Price Moves', 'The clouds build up, people change their minds, and YES climbs. Its price in cents is what the crowd sees as the chance out of 100.'),
    ('The Answer', 'It rained. YES pays $1.00 and NO pays $0. The source named in the rules decides, not the crowd.')],
    'Our own example. On a real exchange the price is set by other buyers and sellers.'),
}
