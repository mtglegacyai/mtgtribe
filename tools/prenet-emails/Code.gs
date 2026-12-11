/**
 * PRENET lead emails for MTG (4 Dec 2026). Lives inside the Google Sheet "PRENET Leads (Responses)":
 * Extensions > Apps Script, paste this whole file over Code.gs, Save, then run setup() once (Run button) and allow access.
 *
 * What it does:
 *  - Every new lead gets the welcome email straight after they opt in (the form's "On form submit" trigger).
 *  - Leads already in the Sheet get it once, in row order (PRENET Emails menu > Send welcome to everyone waiting).
 *  - Broadcasts: write the subject and the message in a new row of the "Broadcasts" tab (paragraphs and links as you like), then
 *    PRENET Emails menu > Test my broadcast draft (to you only) > Send my broadcast draft (to every lead, in the same design).
 *    Quick broadcast: a one-paragraph message typed in a pop-up box.
 *    {{FirstName}} works anywhere in a broadcast (subject and message). A message that uses it greets by itself, so the
 *    automatic "Hi Name," line is left out (MTG, 11 Dec 2026). A lead without a first name gets "friend".
 *  - Free Gmail sends about 100 emails a day from a script. When the day's allowance runs out, the rest wait and an hourly
 *    check carries on the next day, by itself.
 *  - Unsubscribe: type STOP in a lead's "Unsubscribed" column (when they reply STOP) and they get nothing more.
 *  - The follow-up series (SERIES below): day 1, day 3 and onwards after each lead's welcome, by the hourly check.
 * Columns are found by their headings, so the order in the Sheet does not matter. The script adds "Welcome sent",
 * "Series step", "Series sent", "Last broadcast" and "Unsubscribed" at the end the first time it runs.
 */

var SENDER_NAME = 'MTG | Your Digital Architect';
var LINKS = {
  register: 'https://prenet.world/ref/mtg',
  guide: 'https://mtgtribe.com/prenet/what-is-prenet?utm_source=email',
  whatsapp: 'https://wa.me/27721714626?text=Hi%20MTG%2C%20I%20just%20joined%20PRENET%20and%20I%20have%20a%20question.',
  telegram: 'https://t.me/Prenetofficial_Global',
  login: 'https://prenet.world/login',
  site: 'https://mtgtribe.com'
};
var WELCOME = {
  subject: 'Welcome to PRENET, {{FirstName}} 🎉',
  preview: 'Your 5 PRENET links in one place. Save this email.',
  title: 'Welcome to PRENET 🎉',
  body: '<p style="margin:0 0 14px">Welcome, and thank you for taking the time to join PRENET with me. 🙌 You are now one of over 100,000 people building their network before the first project launches.</p>'
};
var KEEP_FOR_TOMORROW = 5;   // never use the very last emails of the day's allowance

// ---------- the email design (the same as 01-welcome.html) ----------
function esc_(s) { return String(s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
function btn_(href, bg, color, text) {
  return '<tr><td style="padding:8px 0"><a href="' + href + '" style="display:block;background:' + bg + ';color:' + color + ';text-decoration:none;border-radius:10px;padding:14px 16px;font-size:16px;font-weight:bold">' + text + '</a></td></tr>';
}
function buildEmail_(o) {   // o: {preview, title, firstName, bodyHtml, campaign}
  var c = '&utm_campaign=' + encodeURIComponent(o.campaign || 'email');
  return '<div style="display:none;max-height:0;overflow:hidden">' + esc_(o.preview) + '</div>' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#eef1f8;padding:20px 0;font-family:Arial,Helvetica,sans-serif"><tr><td align="center">' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:560px;background:#ffffff;border-radius:14px;overflow:hidden">' +
    '<tr><td style="background:#0a1440;padding:22px 26px;text-align:center"><div style="color:#ffd955;font-size:13px;font-weight:bold;letter-spacing:2px">MTG 👑 | YOUR DIGITAL ARCHITECT</div>' +
    '<div style="color:#ffffff;font-size:24px;font-weight:bold;margin-top:8px">' + esc_(o.title) + '</div></td></tr>' +
    '<tr><td style="padding:24px 26px 6px;color:#1a2033;font-size:16px;line-height:1.55">' + (o.ownGreeting ? '' : '<p style="margin:0 0 14px">Hi ' + esc_(o.firstName || 'there') + ',</p>') + o.bodyHtml + '</td></tr>' +
    '<tr><td style="padding:4px 26px 10px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#fff8e1;border:2px solid #f5c02a;border-radius:12px"><tr><td style="padding:16px 18px;color:#1a2033;font-size:16px;line-height:1.5">' +
    '<b>Not registered yet?</b> Your free place only counts once your PRENET account exists, and it is free:' +
    '<a href="' + LINKS.register + '" style="display:block;margin-top:12px;background:#f5b60f;color:#1b1300;text-decoration:none;border-radius:10px;padding:14px 16px;font-size:17px;font-weight:bold;text-align:center">Create My Free PRENET Account 👉</a></td></tr></table></td></tr>' +
    '<tr><td style="padding:10px 26px 0;color:#1a2033;font-size:16px;line-height:1.55"><p style="margin:0 0 6px"><b>Save this email.</b> Here are the 4 links you will need:</p></td></tr>' +
    '<tr><td style="padding:6px 26px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0">' +
    btn_(LINKS.guide + c, '#0a1440', '#ffffff', '📘 What Is PRENET? My Simple Guide') +
    btn_(LINKS.whatsapp, '#1fbf5f', '#ffffff', '💬 Chat With Me On WhatsApp') +
    btn_(LINKS.telegram, '#229ed9', '#ffffff', '📣 Join The Official PRENET Telegram') +
    btn_(LINKS.login, '#2f3a5c', '#ffffff', '🔐 Log In To PRENET (Bookmark It)') +
    '</table><p style="margin:8px 0 0;color:#4d5770;font-size:14px;line-height:1.5">The Telegram channel is where PRENET makes its big announcements: the first project, the marketing materials and every important update.</p></td></tr>' +
    '<tr><td style="padding:20px 26px 24px;color:#1a2033;font-size:16px;line-height:1.55"><p style="margin:0 0 14px">Let\'s Get This Crypto! 💪</p>' +
    '<p style="margin:0">Crypto-Regards,<br><b>MTG 👑 | Your Digital Architect</b><br>ℹ️ <a href="' + LINKS.site + '" style="color:#1a56d6">mtgtribe.com</a></p></td></tr>' +
    '<tr><td style="padding:14px 26px 20px;border-top:1px solid #e3e7f0;color:#7a8299;font-size:12px;line-height:1.5">PRENET registration is free. Signing up is not a promise of income.<br>' +
    'You are getting this email because you claimed your free place at mtgtribe.com/prenet. Not for you? Reply STOP and I will remove you.</td></tr>' +
    '</table></td></tr></table>';
}
function plain_(o) {   // the text version, for email apps that do not show designs
  return (o.ownGreeting ? '' : 'Hi ' + (o.firstName || 'there') + ',\n\n') + o.bodyText + '\n\nNot registered yet? Create your free PRENET account: ' + LINKS.register +
    '\n\nSave this email. Your links:\nWhat is PRENET? ' + LINKS.guide + '\nChat with me on WhatsApp: ' + LINKS.whatsapp +
    '\nOfficial PRENET Telegram: ' + LINKS.telegram + '\nLog in to PRENET: ' + LINKS.login +
    "\n\nLet's Get This Crypto! 💪\n\nCrypto-Regards,\nMTG 👑 | Your Digital Architect\nℹ️ mtgtribe.com\n\nPRENET registration is free. Signing up is not a promise of income. Reply STOP to unsubscribe.";
}
function textToHtml_(t) {   // a broadcast typed in the Sheet: paragraphs, line breaks and links
  return esc_(t).split(/\n\s*\n/).map(function (p) {
    return '<p style="margin:0 0 14px">' + p.replace(/\n/g, '<br>').replace(/(https?:\/\/[^\s<]+)/g, '<a href="$1" style="color:#1a56d6">$1</a>') + '</p>';
  }).join('');
}

// ---------- the Sheet ----------
function sheet_() { return SpreadsheetApp.getActiveSpreadsheet().getSheets()[0]; }
function cols_(sh) {
  var head = sh.getRange(1, 1, 1, sh.getLastColumn()).getValues()[0].map(function (h) { return String(h).trim(); });
  ['Welcome sent', 'Series step', 'Series sent', 'Last broadcast', 'Unsubscribed'].forEach(function (h) {
    if (head.indexOf(h) < 0) { head.push(h); sh.getRange(1, head.length).setValue(h); }
  });
  function find(re) { for (var i = 0; i < head.length; i++) if (re.test(head[i])) return i; return -1; }
  return { name: find(/first\s*name/i), email: find(/e-?mail/i), consent: find(/consent/i),
           welcome: head.indexOf('Welcome sent'), step: head.indexOf('Series step'), last: head.indexOf('Series sent'), bcast: head.indexOf('Last broadcast'), unsub: head.indexOf('Unsubscribed') };
}
function leads_() {
  var sh = sheet_(), c = cols_(sh), n = sh.getLastRow();
  if (n < 2) return { sh: sh, c: c, rows: [] };
  var v = sh.getRange(2, 1, n - 1, sh.getLastColumn()).getValues(), seen = {}, rows = [];
  v.forEach(function (r, i) {
    var email = String(r[c.email] || '').trim().toLowerCase();
    var ok = /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email) && !String(r[c.unsub] || '').trim();
    rows.push({ row: i + 2, email: email, name: cap_(String(r[c.name] || '').trim().split(/\s+/)[0]), ok: ok, dup: !!seen[email],
                welcome: r[c.welcome], step: r[c.step], last: r[c.last], bcast: String(r[c.bcast] || '') });
    if (email) seen[email] = true;
  });
  return { sh: sh, c: c, rows: rows };
}
function cap_(n) { return n ? n.charAt(0).toUpperCase() + n.slice(1) : n; }
function quota_() { return MailApp.getRemainingDailyQuota() - KEEP_FOR_TOMORROW; }
function send_(to, subject, o) {
  var name = o.firstName || 'friend', fill = function (t) { return String(t || '').replace(/\{\{\s*first\s*name\s*\}\}/gi, name); };
  if (/\{\{\s*first\s*name\s*\}\}/i.test(o.bodyText || o.bodyHtml)) o.ownGreeting = true;   // the message greets by name itself (MTG, 11 Dec 2026)
  o.bodyHtml = fill(o.bodyHtml); o.bodyText = fill(o.bodyText); o.preview = fill(o.preview); o.title = fill(o.title);
  MailApp.sendEmail({ to: to, subject: fill(subject), name: SENDER_NAME, htmlBody: buildEmail_(o), body: plain_(o) });
}

// ---------- the welcome ----------
function sendWelcomes_() {
  var L = leads_(), sent = 0;
  for (var i = 0; i < L.rows.length; i++) {
    var r = L.rows[i];
    if (!r.ok || r.welcome) continue;
    if (r.dup) { L.sh.getRange(r.row, L.c.welcome + 1).setValue('same email as an earlier row'); continue; }
    if (quota_() <= 0) break;
    var o = { preview: WELCOME.preview, title: WELCOME.title, firstName: r.name, bodyHtml: WELCOME.body, campaign: 'welcome',
              bodyText: 'Welcome, and thank you for taking the time to join PRENET with me. 🙌 You are now one of over 100,000 people building their network before the first project launches.' };
    send_(r.email, WELCOME.subject.replace('{{FirstName}}', r.name || 'friend'), o);
    L.sh.getRange(r.row, L.c.welcome + 1).setValue(new Date()); sent++;
  }
  return sent;
}
// one at a time: a new opt-in and the hourly check never send at the same moment (no double welcomes)
function locked_(fn) {
  var l = LockService.getScriptLock();
  if (!l.tryLock(60000)) return 0;
  try { return fn(); } finally { l.releaseLock(); }
}
function onLeadSubmitted(e) { locked_(sendWelcomes_); }

// ---------- the follow-up series: each lead moves through it from the day of their welcome ----------
// day = days after the welcome. body = the email's own words (HTML); text = the same words for the text version.
// The gold box, the four links, the signature and the footer are added to every one. {{FirstName}} works in subjects.
// The explainer videos play from MTG's Cloudflare storage (vertical, for phones). When MTG posts them on YouTube, put those links here.
var EXPLAINER_1 = 'https://media.bitcoinwealthpays.com/downloads/prenet-explainers/PRENET-Explainer-1-9x16.mp4';
var EXPLAINER_2 = 'https://media.bitcoinwealthpays.com/downloads/prenet-explainers/PRENET-Explainer-2-9x16.mp4';
var GUIDE = 'https://mtgtribe.com/prenet/what-is-prenet?utm_source=email&utm_campaign=series';
function cta_(href, bg, color, text) {
  return '<a href="' + href + '" style="display:block;margin:0 0 16px;background:' + bg + ';color:' + color + ';text-decoration:none;border-radius:10px;padding:14px 16px;font-size:16px;font-weight:bold;text-align:center">' + text + '</a>';
}
function p_(t) { return '<p style="margin:0 0 14px">' + t + '</p>'; }
var SERIES = [
  { day: 1, subject: '{{FirstName}}, is your PRENET account really active? 🔐', preview: 'A quick check that takes one tap.',
    title: 'One Quick Check 🔐',
    body: '<p style="margin:0 0 14px">Opting in on my page is not the same as having a PRENET account. Your place in the four team structures only exists once your account does.</p>' +
          '<p style="margin:0 0 14px">So tap <b>Log In To PRENET</b> below. If you can log in, you are set ✔️ Bookmark that page.</p>' +
          '<p style="margin:0 0 14px">If you cannot, tap <b>Create My Free PRENET Account</b> in the gold box. It is free, and your place in line starts the moment you register.</p>' +
          '<p style="margin:0 0 14px">Stuck anywhere? Tap <b>Chat With Me On WhatsApp</b> and I will help you myself.</p>',
    text: 'Opting in on my page is not the same as having a PRENET account. Your place in the four team structures only exists once your account does.\n\nSo log in to PRENET (link below). If you can, you are set. Bookmark that page.\n\nIf you cannot, create your free PRENET account. It is free, and your place in line starts the moment you register.\n\nStuck anywhere? Chat with me on WhatsApp and I will help you myself.' },
  { day: 3, subject: 'PRENET in 60 seconds 🏟️', preview: 'Picture a stadium that opens before the first match.',
    title: 'PRENET In 60 Seconds 🏟️',
    body: '<p style="margin:0 0 14px">Picture a stadium that opens before the first match is even announced. Your seat is free, and everyone who arrives after you sits behind you.</p>' +
          '<p style="margin:0 0 14px">That is PRENET: first the community, then the projects. One free sign-up places you in four team structures at once, and new projects connect later, only if you choose.</p>' +
          '<p style="margin:0 0 14px">Over 100,000 people have already taken their seat.</p>' +
          '<a href="' + EXPLAINER_1 + '" style="display:block;margin:0 0 16px;background:#e62117;color:#ffffff;text-decoration:none;border-radius:10px;padding:14px 16px;font-size:16px;font-weight:bold;text-align:center">▶ Watch My 52 Second Explainer</a>' +
          '<p style="margin:0 0 14px">In my next email: the four team structures, in plain words.</p>',
    text: 'Picture a stadium that opens before the first match is even announced. Your seat is free, and everyone who arrives after you sits behind you.\n\nThat is PRENET: first the community, then the projects. One free sign-up places you in four team structures at once, and new projects connect later, only if you choose.\n\nOver 100,000 people have already taken their seat.\n\nWatch my 52 second explainer: ' + EXPLAINER_1 + '\n\nIn my next email: the four team structures, in plain words.' },
  { day: 5, subject: 'Your 4 PRENET teams, in plain words 🧩', preview: 'Matrix, Global Line, Unilevel and Binary, explained simply.',
    title: 'Your 4 Teams 🧩',
    body: p_('One free registration placed you in four team structures at once. Here they are, in plain words:') +
          p_('<b>1. Global Line:</b> everyone who joins PRENET after you, anywhere in the world, lines up behind you.') +
          p_('<b>2. Matrix:</b> up to 3 people sit directly under each person, and the levels fill up one by one.') +
          p_('<b>3. Unilevel:</b> the people you invite yourself, and the people they invite.') +
          p_('<b>4. Binary:</b> two team sides, left and right. People placed from above can land in your team too.') +
          cta_(GUIDE + '#structures', '#0a1440', '#ffffff', '🧩 See The 4 Structures, Drawn Out') +
          p_('In my next email: a 50 second video on why so many people keep starting from zero.'),
    text: 'One free registration placed you in four team structures at once:\n\n1. Global Line: everyone who joins PRENET after you, anywhere in the world, lines up behind you.\n2. Matrix: up to 3 people sit directly under each person, and the levels fill up one by one.\n3. Unilevel: the people you invite yourself, and the people they invite.\n4. Binary: two team sides, left and right. People placed from above can land in your team too.\n\nSee the 4 structures, drawn out: ' + GUIDE + '#structures' },
  { day: 7, subject: 'Why start from zero every time? 📱', preview: 'The phone that deletes all your contacts.',
    title: 'Never Start From Zero Again 📱',
    body: p_('You join a new company and build a team for months. Then it closes, or you move on, and your team is gone. Back to zero.') +
          p_('It is like a phone that deletes all your contacts every time you upgrade.') +
          p_('PRENET fixes that: you build your network once, and when new projects launch, your structure moves with you, fully preserved, with one PRENET login.') +
          cta_(EXPLAINER_2, '#e62117', '#ffffff', '▶ Watch My 50 Second Explainer'),
    text: 'You join a new company and build a team for months. Then it closes, or you move on, and your team is gone. Back to zero.\n\nIt is like a phone that deletes all your contacts every time you upgrade.\n\nPRENET fixes that: you build your network once, and when new projects launch, your structure moves with you, fully preserved, with one PRENET login.\n\nWatch my 50 second explainer: ' + EXPLAINER_2 },
  { day: 10, subject: 'Your PRENET link is your seat number 🎟️', preview: 'Where to find it, and how to share it the right way.',
    title: 'Your Link Is Your Seat Number 🎟️',
    body: p_('Your PRENET account comes with your own personal invitation link. Everyone who registers through it joins your team.') +
          p_('<b>Where to find it:</b> tap Log In To PRENET below, and look for your personal invitation link in your back office. Copy it.') +
          p_('<b>How to share it:</b> send it to people you know who are tired of starting from zero. Forward them my short videos so they understand first. No spam: PRENET asks every member to share in a fair and friendly way.') +
          p_('Not sure where to start? Tap <b>Chat With Me On WhatsApp</b> and I will show you.'),
    text: 'Your PRENET account comes with your own personal invitation link. Everyone who registers through it joins your team.\n\nWhere to find it: log in to PRENET and look for your personal invitation link in your back office. Copy it.\n\nHow to share it: send it to people you know who are tired of starting from zero. Forward them my short videos so they understand first. No spam: PRENET asks every member to share in a fair and friendly way.\n\nNot sure where to start? Chat with me on WhatsApp and I will show you.' },
  { day: 14, subject: 'What PRENET is, and what it is NOT ✔️', preview: 'Straight answers, so you can share it with confidence.',
    title: 'What PRENET Is, And Is NOT',
    body: p_('Straight answers, from PRENET\'s own rules:') +
          p_('✔️ <b>It is</b> a free platform to build your network in advance, before the projects arrive.') +
          p_('✖️ <b>It is not an investment:</b> no money goes in, and no returns are promised.') +
          p_('✖️ <b>It is not an income system:</b> PRENET itself pays no commissions or payouts.') +
          p_('✖️ <b>It is not a product seller:</b> partner projects connect later, and you choose which ones you join. Each project may have its own terms.') +
          cta_(GUIDE + '#legit', '#0a1440', '#ffffff', '🛡️ Is PRENET Legit? Read My Answer'),
    text: 'Straight answers, from PRENET\'s own rules:\n\nIt is a free platform to build your network in advance, before the projects arrive.\nIt is not an investment: no money goes in, and no returns are promised.\nIt is not an income system: PRENET itself pays no commissions or payouts.\nIt is not a product seller: partner projects connect later, and you choose which ones you join. Each project may have its own terms.\n\nIs PRENET legit? Read my answer: ' + GUIDE + '#legit' },
  { day: 21, subject: "Don't miss the first project 📣", preview: 'Where the big announcements happen.',
    title: "Don't Miss The First Project 📣",
    body: p_('The first projects are on their way, and PRENET announces them in its official Telegram channel: the launch news, the marketing materials and every important update.') +
          p_('So two things today:') +
          p_('<b>1.</b> Tap <b>Join The Official PRENET Telegram</b> below, if you have not yet.') +
          p_('<b>2.</b> Join my WhatsApp group for my Zoom trainings, where I walk you through each step live.') +
          cta_('https://mtgtribe.com/group', '#1fbf5f', '#ffffff', '💬 Join My WhatsApp Group'),
    text: 'The first projects are on their way, and PRENET announces them in its official Telegram channel: the launch news, the marketing materials and every important update.\n\n1. Join the official PRENET Telegram (link below), if you have not yet.\n2. Join my WhatsApp group for my Zoom trainings: https://mtgtribe.com/group' }
];
function sendSeries_() {
  var L = leads_(), sent = 0, now = new Date();
  for (var i = 0; i < L.rows.length; i++) {
    var r = L.rows[i];
    if (!r.ok || r.dup || !(r.welcome instanceof Date)) continue;
    var step = Number(r.step) || 0;
    if (step >= SERIES.length) continue;
    var e = SERIES[step];
    if ((now - r.welcome) / 86400000 < e.day) continue;
    if (r.last instanceof Date && (now - r.last) / 3600000 < 20) continue;   // never two series emails within 20 hours
    if (e.body.indexOf('{{') >= 0) continue;            // an email still waiting for a link from MTG is never sent
    if (quota_() <= 0) break;
    send_(r.email, e.subject.replace('{{FirstName}}', r.name || 'friend'),
          { preview: e.preview, title: e.title, firstName: r.name, bodyHtml: e.body, bodyText: e.text, campaign: 'day' + e.day });
    L.sh.getRange(r.row, L.c.step + 1).setValue(step + 1); L.sh.getRange(r.row, L.c.last + 1).setValue(now); sent++;
  }
  return sent;
}

// ---------- broadcasts ----------
function bsheet_() {
  var ss = SpreadsheetApp.getActiveSpreadsheet(), b = ss.getSheetByName('Broadcasts');
  if (!b) { b = ss.insertSheet('Broadcasts'); b.appendRow(['ID', 'Created', 'Subject', 'Message', 'Status']); }
  if (!b.getRange(1, 4).getNote()) b.getRange(1, 4).setNote('Write your message in a new row: subject in C, message in D, Status (E) empty. New line inside a cell: Ctrl+Enter (Mac: Cmd+Enter). An empty line between paragraphs. Paste links as they are.');
  return b;
}
function draft_() {   // the newest row of the Broadcasts tab with a subject and a message, not sent yet
  var b = bsheet_(), v = b.getDataRange().getValues();
  for (var i = v.length - 1; i >= 1; i--) {
    if (String(v[i][2]).trim() && String(v[i][3]).trim() && !String(v[i][4]).trim()) return { row: i + 1, subject: String(v[i][2]).trim(), text: String(v[i][3]) };
  }
  return null;
}
function testDraft() {
  var ui = SpreadsheetApp.getUi(), d = draft_(), me = Session.getEffectiveUser().getEmail();
  if (!d) { ui.alert('No draft found', 'In the Broadcasts tab, write the subject in column C and your message in column D of a new row, and leave Status (column E) empty. Then try again.', ui.ButtonSet.OK); return; }
  send_(me, '[TEST] ' + d.subject, { preview: d.text.split('\n')[0].slice(0, 90), title: d.subject, firstName: 'MTG', bodyHtml: textToHtml_(d.text), bodyText: d.text, campaign: 'test' });
  ui.alert('Test sent to ' + me, 'Open it on your phone and tap every link. If it looks right, choose PRENET Emails > Send my broadcast draft.', ui.ButtonSet.OK);
}
function sendDraft() {
  var ui = SpreadsheetApp.getUi(), d = draft_();
  if (!d) { ui.alert('No draft found', 'In the Broadcasts tab, write the subject in column C and your message in column D of a new row, and leave Status (column E) empty.', ui.ButtonSet.OK); return; }
  var L = leads_(), n = L.rows.filter(function (r) { return r.ok && !r.dup; }).length;
  var go = ui.alert('Send it?', 'Subject: ' + d.subject + '\n\nThis goes to ' + n + ' leads. Today you can send about ' + Math.max(0, quota_()) +
                    ' more; the rest go out automatically over the next days.', ui.ButtonSet.YES_NO);
  if (go !== ui.Button.YES) return;
  var b = bsheet_(), id = 'B' + Utilities.formatDate(new Date(), Session.getScriptTimeZone(), 'yyyyMMdd-HHmm');
  b.getRange(d.row, 1).setValue(id); b.getRange(d.row, 2).setValue(new Date()); b.getRange(d.row, 5).setValue('Sending');
  var k = locked_(continueBroadcasts_);
  ui.alert('Broadcast started', k + ' sent now. The rest (if any) go out by themselves as the daily allowance allows. Column E says Done when everyone has it.', ui.ButtonSet.OK);
}
function newBroadcast() {
  var ui = SpreadsheetApp.getUi();
  var s = ui.prompt('Quick broadcast (1 of 2)', 'Subject line (for example: Zoom call tonight at 8 pm SAST 🎥):', ui.ButtonSet.OK_CANCEL);
  if (s.getSelectedButton() !== ui.Button.OK || !s.getResponseText().trim()) return;
  var m = ui.prompt('Quick broadcast (2 of 2)', 'Your message, one paragraph (this box takes one line; for paragraphs, use the Broadcasts tab). Links can be pasted as they are. Your PRENET links and your signature are added for you.', ui.ButtonSet.OK_CANCEL);
  if (m.getSelectedButton() !== ui.Button.OK || !m.getResponseText().trim()) return;
  var L = leads_(), n = L.rows.filter(function (r) { return r.ok && !r.dup; }).length;
  var go = ui.alert('Send it?', 'Subject: ' + s.getResponseText() + '\n\nThis goes to ' + n + ' leads. Today you can send about ' + Math.max(0, quota_()) +
                    ' more; the rest go out automatically over the next days.\n\nTip: use "Send me a test first" before a real broadcast.', ui.ButtonSet.YES_NO);
  if (go !== ui.Button.YES) return;
  var id = 'B' + Utilities.formatDate(new Date(), Session.getScriptTimeZone(), 'yyyyMMdd-HHmm');
  bsheet_().appendRow([id, new Date(), s.getResponseText().trim(), m.getResponseText(), 'Sending']);
  var k = locked_(continueBroadcasts_);
  ui.alert('Broadcast started', k + ' sent now. The rest (if any) go out by themselves as the daily allowance allows.', ui.ButtonSet.OK);
}
function continueBroadcasts_() {
  var b = bsheet_(), v = b.getDataRange().getValues(), sent = 0;
  for (var i = 1; i < v.length; i++) {
    if (v[i][4] !== 'Sending') continue;
    var id = v[i][0], subject = v[i][2], text = String(v[i][3]), L = leads_(), left = 0;
    for (var j = 0; j < L.rows.length; j++) {
      var r = L.rows[j];
      if (!r.ok || r.dup || r.bcast === id) continue;
      if (quota_() <= 0) { left++; continue; }
      send_(r.email, subject, { preview: text.split('\n')[0].slice(0, 90), title: subject, firstName: r.name, bodyHtml: textToHtml_(text), bodyText: text, campaign: id });
      L.sh.getRange(r.row, L.c.bcast + 1).setValue(id); sent++;
    }
    if (!left) b.getRange(i + 1, 5).setValue('Done ' + Utilities.formatDate(new Date(), Session.getScriptTimeZone(), 'd MMM yyyy HH:mm'));
  }
  return sent;
}
function sendTestToMe() {   // a broadcast preview, or the welcome, to the Sheet owner only
  var me = Session.getEffectiveUser().getEmail(), ui = SpreadsheetApp.getUi();
  var m = ui.prompt('Send me a test', 'Paste a broadcast message to test it, or leave this empty to test the welcome email.', ui.ButtonSet.OK_CANCEL);
  if (m.getSelectedButton() !== ui.Button.OK) return;
  var t = m.getResponseText().trim();
  if (!t) send_(me, '[TEST] ' + WELCOME.subject.replace('{{FirstName}}', 'MTG'), { preview: WELCOME.preview, title: WELCOME.title, firstName: 'MTG', bodyHtml: WELCOME.body, bodyText: 'Welcome test.', campaign: 'test' });
  else send_(me, '[TEST] Broadcast', { preview: t.slice(0, 90), title: 'Broadcast test', firstName: 'MTG', bodyHtml: textToHtml_(t), bodyText: t, campaign: 'test' });
  ui.alert('Sent to ' + me + '. Check your inbox (and Promotions or Spam the first time).');
}

// ---------- the hourly check, the menu, the one-time setup ----------
function hourly() { locked_(function () { sendWelcomes_(); continueBroadcasts_(); sendSeries_(); }); }
function sendWelcomeNow() { var k = locked_(sendWelcomes_); SpreadsheetApp.getUi().alert(k + ' welcome emails sent. ' + Math.max(0, quota_()) + ' left for today.'); }
function onOpen() {
  SpreadsheetApp.getUi().createMenu('PRENET Emails')
    .addItem('Send me a test first', 'sendTestToMe')
    .addItem('Send welcome to everyone waiting', 'sendWelcomeNow')
    .addSeparator()
    .addItem('Test my broadcast draft', 'testDraft')
    .addItem('Send my broadcast draft', 'sendDraft')
    .addItem('Quick broadcast (one paragraph)', 'newBroadcast')
    .addToUi();
}
function setup() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  ScriptApp.getProjectTriggers().forEach(function (t) { ScriptApp.deleteTrigger(t); });
  ScriptApp.newTrigger('onLeadSubmitted').forSpreadsheet(ss).onFormSubmit().create();
  ScriptApp.newTrigger('hourly').timeBased().everyHours(1).create();
  cols_(sheet_()); bsheet_();
  Logger.log('Ready. Emails left today: ' + MailApp.getRemainingDailyQuota());
}
