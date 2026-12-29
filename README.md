# Get Me Paid

Put in who owes you money. It writes the three emails you keep avoiding, knows which one is due today, opens it in your mail app and puts the reminders in your calendar.

## What it does for you
- **Before:** a late invoice and a half-written email full of sorry.
- **After:** friendly, firm and final are written with the amount and the dates, today's one is open in your mail app, and the next two are in your calendar.

## Use it
- **On a phone or computer:** open `index.html` (or the web page linked on this repo). Fill in the name, the invoice, the amount and the date. Press Open it in my email, then I sent it. Put all 3 in my calendar saves a calendar file. They paid! closes it. Paste a draft of your own at the bottom to see the soft words washed out.
- **With Claude:** `skill/get-me-paid/` does it from your invoices folder: finds what is late, writes each reminder, and stops before sending.

Nothing you type leaves your browser, and there is no sign-up.

## What it does not do
General wording, not legal advice. Late fees and next steps depend on your contract and where you live. No email goes out until you press send.

## Install the Claude skill
Copy `skill/get-me-paid` into `~/.claude/skills/`, then say "who owes me money? write the reminders".

## Test it
`python test.py` uses the page from start to end in a real browser (needs Python with Playwright) and fails if a step breaks or the page asks the internet for anything.

From the Ask Claude series by @builtwitharrol ("The Client Owes Me $640"). Not made by or affiliated with Anthropic. MIT licence.
