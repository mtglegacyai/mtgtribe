"""The top of every page: the heading (the part in <em> gets the colours), one lead, the steps that run beside the moving scene, and one calm note. The scenes are in
src/stage.js, one per key, and each step here is one part of that scene: same number, same order (build.py stops when they differ). Words: ours, facts from neural.py's sources."""
TOPIC = {
 'what': ('What Is <em>Neural Bet?</em>', 'A service inside Telegram that says it buys YES and NO on one question for less than $1.00 together. You lend the money. Half of any gain is yours.', [
    ('YES On Polymarket', 'A YES ticket for 48\u00a2. It pays $1.00 if Bitcoin rises, and $0 if it falls.'),
    ('NO On Kalshi', 'A NO ticket for 49\u00a2, on the same question. It pays $1.00 if Bitcoin falls.'),
    ('The Gap', '48\u00a2 + 49\u00a2 = 97\u00a2. When both exchanges give the same answer, one of the two pays $1.00. The 3\u00a2 in between must first cover both exchanges\u2019 fees.'),
    ('You Lend, You Share', 'You don\u2019t trade. You lend digital dollars to its company, from $100, and half of any gain is yours. You can also lose what you lend.')],
    'An independent guide, not Neural Bet\u2019s website. The prices are the example from its own guide.'),
 'how': ('How Does <em>Neural Bet Work?</em>', 'One loop that runs all day: five steps, from two prices to one line in your list.', [
    ('Watch', 'The engine reads the prices on both exchanges, question by question.'),
    ('Match', 'The same question, the same deadline and the same rules on both sides. If one of them differs, it isn\u2019t a pair.'),
    ('Compute', 'It adds up both prices and the fees. The gap must reach 3%, says its guide. Too small? It waits for the next one.'),
    ('Buy Both', 'Both orders go out together, so that no ticket is left alone.'),
    ('Report', 'The trade appears in your app, line by line.')],
    'This is how Neural Bet describes it. The public records also show 30 sports bets. <a href="{rec}">See what they show</a>.'),
 'team': ('Who Is Behind <em>Neural Bet?</em>', 'Two co-founders: Pierre Lavarague from the product side of crypto, and Lucas Caporgno from the markets side.', [
    ('Pierre Lavarague', 'The product side. The team lists three years at Trust Wallet, then Bitpanda, and advisory work for Kiln and Mobula.'),
    ('Lucas Caporgno', 'The markets side. The team presents Lucas as a fund manager who oversees $90 million, and an expert in prediction markets.'),
    ('Together', 'One knows how to build a crypto app that people use every day. The other knows what trading on real markets asks for. That is how its guide puts it.')],
    'Backgrounds as presented by the team. We haven\u2019t confirmed them from outside.'),
 'app': ('How Does <em>The App Work?</em>', 'It opens inside Telegram: nothing to download, no new password. You open it, you fund it, you follow it.', [
    ('You Open It', 'On the way home, in a queue, on the sofa. Tap <b>Open Dashboard</b> in the Telegram chat, and the app fills your screen.'),
    ('You Fund It', 'Tap <b>Receive</b>, copy your address, and send digital dollars from your exchange. Look at the Auto-deposit switch first: while it is green, new money is lent at once.'),
    ('You Follow It', 'Every trade is a line with its result, the small losses too. The list is written by the company, and it isn\u2019t live.')],
    'The amounts are sample data, not a forecast.'),
 'track': ('What Will You See <em>Each Day?</em>', 'Every trade becomes a line, and the app adds the lines up by day, week and month.', [
    ('The Curve', 'Your gains so far. It climbs when trades gain, and dips when they don\u2019t.'),
    ('Each Line', 'One trade: the question, the time, and the result in dollars. A loss stays in the list, with its minus sign.'),
    ('The Count', 'How many trades, how many gained, how many lost. It counts trades, not dollars.'),
    ('The Scale', 'On $100 lent, one trade moves cents, up or down. A day is all of them added together.')],
    'A sample day, drawn by us. It is not a forecast.'),
 'money': ('Where Does <em>Your Money Go?</em>', 'First into your own Neural Wallet. Then, as a loan, to the company behind Neural Bet. One switch decides when.', [
    ('Your Wallet', 'Digital dollars land in your Neural Wallet. Only you hold its key, so only you can send them.'),
    ('The Switch', 'It is called Auto-deposit, and it is on from the start. While it is on, what arrives is lent at once, without another question.'),
    ('The Loan', 'The money moves through ULENDY, a lending program, to Neural Yield LLC. From then on the company has it, and owes it to you.'),
    ('The Way Back', 'You ask for a withdrawal, and the terms of your loan say when it is paid.')],
    'It is an unsecured loan: if the company doesn\u2019t repay, nothing is set aside to pay you back.'),
 'io': ('How Do <em>Deposits And Withdrawals Work?</em>', 'You start from <b>$100</b> in digital dollars, or <b>$200</b> by bank card. You withdraw from <b>$5</b>, with no exit fee.', [
    ('Deposit', 'Choose the coin and the network in the app, copy your address, and send from your exchange. The same coin and the same network on both sides, every time.'),
    ('Follow It', 'Each transfer has a hash, a long code that works like a tracking number. Paste it into Polygonscan and you see it arrive.'),
    ('Withdraw', 'You ask, it is approved, and it lands in your Neural Wallet. The videos say minutes, and 48 hours at most. The terms name no time.')],
    'Paid by card? Then nothing can leave for 30 days.'),
 'split': ('Who Gets <em>The Gain?</em>', 'Half of each gain is yours, after fees. The other half is Neural Bet\u2019s, and most of that goes to the people who bring in others.', [
    ('You: 50%', 'Half of every gain, after the exchanges\u2019 fees. No gain, no charge.'),
    ('Introducers: 35%', 'Shared over up to 10 levels. It comes out of gains, never out of a deposit.'),
    ('The Company: 15%', 'The part Neural Bet keeps for itself.')],
    'The split is for gains only. A loss is not shared 50/50.'),
 'results': ('What Do <em>The Results Show?</em>', 'Neural Bet publishes every day since 11 March 2026. Here they are, all {days} of them, one bar for each day.', [
    ('{up} Days Up', 'Each bar is one day, exactly as its website shows it. The tallest is 1.3%.'),
    ('Month By Month', 'The same days, in months: from {lo}% to {hi}%. The calls speak of 13% to 20%, and say it isn\u2019t guaranteed.'),
    ('{dn} Days Down', 'So few losing days make one question bigger: who has checked them? Nobody outside the company, that we could find.')],
    'Neural Bet\u2019s own figures, read on {read}. December isn\u2019t finished yet.'),
 'nums': ('Every Number, <em>Checked</em>', 'Two hours of its videos and calls, word by word, next to Neural Bet\u2019s own documents.', [
    ('The Smallest Start', '<b>$100</b> with crypto, <b>$200</b> by card. Its written guide still says $3,000, and its tutorial says it depends on your region. Go by what your own app shows.'),
    ('A Withdrawal', 'Minutes, say the videos, and 48 hours at most. The terms name no time: the Market Terms of your loan decide.'),
    ('A Month', '13% to 20%, say the calls, and not guaranteed. The documents say it can be zero.')],
    'A video can be older than a document, and it can be a member speaking, not the company.'),
 'risk': ('What Are <em>The Risks?</em>', 'Yes, you can lose money, and Neural Bet\u2019s own documents say so. Four moments decide how a round ends.', [
    ('Two Judges, Two Answers', 'Each exchange has its own source for the answer. If they disagree, both tickets can lose.'),
    ('One Side Sells Out', 'YES is bought, and NO is gone. One ticket alone is a bet.'),
    ('The Price Moves First', 'NO was 49\u00a2 a moment ago, and now it is 53\u00a2. The pair costs $1.01, and the fees come on top.'),
    ('Someone Else Holds The Money', 'Once it is lent, you depend on the company as well as on the tickets. If it doesn\u2019t repay, nothing is set aside.')],
    ''),
 'terms': ('What Do <em>The Terms Say?</em>', 'You accept them with one tap. These are four things that tap agrees to, from {terms}.', [
    ('An Unsecured Loan', 'You are the lender. If the company doesn\u2019t repay, nothing is set aside to pay you back. That is article 4.'),
    ('You Can Lose It All', 'All of the money you lend. If the loan\u2019s terms allow it, a loss the company declares also lowers your balance.'),
    ('Auto-Deposit', 'On from the start. Switching it off doesn\u2019t end loans already made. That is article 10.'),
    ('One Tap', '\u201cI accept.\u201d So read the ten lines on this page first, and the Market Terms inside the app.')],
    ''),
 'legit': ('Is Neural Bet <em>Legit?</em>', '<b>We can\u2019t confirm it yet.</b> Members have been paid. Still missing: an audit, a licence, and the other accounts it trades from.', [
    ('Answered Yes', 'It publishes its losing days, and its risks are written in plain words.'),
    ('Answered No', 'Neither company is a licensed financial institution. And once it is lent, the money no longer stays in your own name.'),
    ('Still Open', 'The real trades, an outside audit, a withdrawal we tried ourselves, and where the gains come from.')],
    'So we don\u2019t call it a scam, and we don\u2019t call it safe. The records below show what we could check ourselves.'),
 'start': ('Get Started In <em>5 Steps</em>', 'This is how a Neural Bet account is opened, and what to look at before each tap.', [
    ('The Link', 'Neural Bet is joined by invitation. The link comes from the person who told you about it, and it opens the app\u2019s chat in Telegram.'),
    ('Start', 'Telegram shows what the bot does. Tap <b>Start</b>.'),
    ('Read, Then Accept', 'This is where you agree to the unsecured loan. Read <a href="{terms_u}">the ten lines that matter</a> first. Then the choice is yours.'),
    ('Open The App', 'Tap <b>Open Dashboard</b>. Look at the Auto-deposit switch, and copy your wallet key onto paper.'),
    ('Deposit', 'From $100 with crypto, or $200 by card. Send a small amount first, and test a withdrawal before you add more.')],
    ''),
 'b_what': ('What Is A <em>Prediction Market?</em>', 'A place where people buy and sell YES and NO tickets on a question. The right ticket pays $1.00, and the other one pays $0.', [
    ('One Question', 'Will it rain in Johannesburg tomorrow? It ends in YES or NO, and nothing in between.'),
    ('Two Tickets', 'YES costs 62\u00a2 and NO costs 39\u00a2. Each one pays $1.00 if it is right, and $0 if it isn\u2019t.'),
    ('The Price Moves', 'The clouds build up, people change their minds, and YES climbs. Its price in cents is what the crowd sees as the chance out of 100.'),
    ('The Answer', 'It rained. YES pays $1.00 and NO pays $0. The source named in the rules decides, not the crowd.')],
    'Our own example. On a real exchange the price is set by other buyers and sellers.'),
}
