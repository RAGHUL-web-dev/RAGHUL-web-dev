// Adds a guestbook signature from an issue-form submission and re-renders the README section.
// Runs inside actions/github-script: module.exports = async ({ github, context, core }) => { ... }
const fs = require('fs');
const path = require('path');

const ROOT = process.env.GITHUB_WORKSPACE || process.cwd();
const ENTRIES = path.join(ROOT, 'guestbook', 'entries.json');
const README = path.join(ROOT, 'README.md');
const START = '<!-- GUESTBOOK:START -->';
const END = '<!-- GUESTBOOK:END -->';
const SHOW = 6;
const MAX_LEN = 140;

// Pull the "Message" field out of an issue-form body ("### Message\n\n<text>").
function extractMessage(body) {
  const m = /###\s*Message\s*\n([\s\S]*?)(?:\n###\s|$)/i.exec(body || '');
  return (m ? m[1] : body || '').trim();
}

// Make user text safe to drop into README HTML: no links, mentions, markup or newlines.
function sanitize(text) {
  let s = String(text)
    .replace(/_No response_/g, '')
    .replace(/<!--[\s\S]*?-->/g, ' ')
    .replace(/<[^>]*>/g, ' ')                      // html tags
    .replace(/\b(?:https?|ftp):\/\/\S+/gi, '')      // urls
    .replace(/\bwww\.\S+/gi, '')
    .replace(/\b[\w.-]+\.(?:com|net|org|io|xyz|ru|ly|gg|me|co|app|dev)\b\S*/gi, '')
    .replace(/[\r\n\t]+/g, ' ')
    .replace(/\s{2,}/g, ' ')
    .trim();
  const chars = Array.from(s);
  if (chars.length > MAX_LEN) s = chars.slice(0, MAX_LEN - 1).join('').trimEnd() + '…';
  return s
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;')
    .replace(/[@\\`*_[\]|#~!]/g, (c) => '&#' + c.charCodeAt(0) + ';'); // no mentions or markdown
}

function render(entries) {
  if (!entries.length) {
    return `${START}\n<p align="center"><sub>No signatures yet. Be the first to sign!</sub></p>\n${END}`;
  }
  const rows = entries.slice(0, SHOW).map((e) => {
    const date = new Date(e.date).toLocaleDateString('en-GB', { day: '2-digit', month: 'short', year: 'numeric', timeZone: 'UTC' });
    return `<tr>
<td width="56" align="center"><a href="https://github.com/${e.login}"><img src="https://github.com/${e.login}.png?size=64" width="36" height="36" alt="${e.login}"/></a></td>
<td><a href="https://github.com/${e.login}"><b>${e.login}</b></a> <sub>· ${date}</sub><br/>${e.message}</td>
</tr>`;
  });
  const more = entries.length > SHOW ? `\n<p align="center"><sub>+ ${entries.length - SHOW} more signatures in <a href="./guestbook/entries.json">guestbook/entries.json</a></sub></p>` : '';
  return `${START}\n<table align="center">\n${rows.join('\n')}\n</table>${more}\n${END}`;
}

function updateReadme(entries) {
  const readme = fs.readFileSync(README, 'utf8');
  const re = new RegExp(`${START}[\\s\\S]*?${END}`);
  if (!re.test(readme)) throw new Error('Guestbook markers not found in README.md');
  fs.writeFileSync(README, readme.replace(re, render(entries)));
}

function addEntry(entries, { login, message, date }) {
  const rest = entries.filter((e) => e.login.toLowerCase() !== login.toLowerCase());
  return [{ login, message, date }, ...rest];
}

module.exports = async ({ github, context, core }) => {
  const issue = context.payload.issue;
  const login = issue.user.login;
  const reply = (body) => github.rest.issues.createComment({ ...context.repo, issue_number: issue.number, body });
  const close = (reason) => github.rest.issues.update({ ...context.repo, issue_number: issue.number, state: 'closed', state_reason: reason });

  if (issue.user.type === 'Bot') { await close('not_planned'); return; }

  const message = sanitize(extractMessage(issue.body));
  if (!message) {
    await reply(`Hi @${login}, the message came through empty after removing links and formatting. Please open a new guestbook issue with a short text message.`);
    await close('not_planned');
    core.setOutput('changed', 'false');
    return;
  }

  const entries = fs.existsSync(ENTRIES) ? JSON.parse(fs.readFileSync(ENTRIES, 'utf8')) : [];
  const next = addEntry(entries, { login, message, date: issue.created_at });
  fs.mkdirSync(path.dirname(ENTRIES), { recursive: true });
  fs.writeFileSync(ENTRIES, JSON.stringify(next, null, 2) + '\n');
  updateReadme(next);

  await reply(`Thanks for signing, @${login}! 🎉 Your message will appear on the profile in a minute:\n\n> ${message}\n\nhttps://github.com/${context.repo.owner}`);
  await close('completed');
  core.setOutput('changed', 'true');
};

module.exports._internal = { extractMessage, sanitize, render, addEntry, updateReadme };
