# n8n Automation Starter Pack

**Version: 1.3.2**  •  **Price: US$49 one-off**  •  Works offline, no account needed

## What's new in v1.3.0 (Dec 2026)

- New **Workflow Dashboard** (`workflows.html`): a realistic view of all 3 workflows — nodes, connections, and a one-tap test run that shows the sheet row and email draft it would create, all on your device.
- New **validator** (`validate.py --check`): checks every workflow file is valid JSON, inactive, and that every connection points to a node that exists.
- Fixed: the invoice due-date and enquiry-summary fields now use real n8n expressions instead of literal placeholder text, so they fill in from the incoming order/enquiry.
- Navy / teal / gold theme, 18px text, Settings and Help & Privacy screens in the dashboard.

## Settings, help, privacy & offline mode

- **Settings:** in-app Settings screen (HTML products) or `config.example.json` / `--settings` (Python products). Change names, defaults, and limits there — no code editing needed for everyday changes.
- **Help:** in-app Help screen, plus this README. Every screen and button is labelled in plain English.
- **Privacy:** see `PRIVACY.md` in this pack. Works offline, no account, no tracking, nothing sent anywhere.
- **Offline mode:** the built-in features run on your own device with no internet connection and no API key. A live connection, if you want one later, needs your own account/API key — see the Honest limits section below.


**Price: US$49 one-off**
**By Joel Garland — Xgo AI**

## What it is

Three simple, ready-to-import n8n workflow files for a small business. Each one does one job, end to end, and is clearly labelled so you can see what happens at each step.

## What is included

- `01-lead-to-sheet-and-email.json` — New form / lead → Google Sheet + email notification
- `02-order-to-invoice-draft.json` — New order → invoice draft email
- `03-enquiry-to-log-and-auto-reply.json` — New email enquiry → spreadsheet log + auto-reply draft
- `README.md` — this file, with setup steps for each workflow

## What you need before you start

- Your own n8n instance (self-hosted, or n8n Cloud). This pack does **not** include n8n itself.
- Your own accounts and API credentials for the tools each workflow uses (Google Sheets, Gmail / email, your form tool, your order system). Do **not** put real passwords or API keys into the workflow files, and do not share the files once your credentials are in them.
- A few minutes to connect each node to your own accounts in n8n.


## Quick start in 2 minutes

1. **Minute 0–1:** In n8n, go to **Workflows → Import from file** and choose `01-lead-to-sheet-and-email.json`. Run `python3 -m json.tool 01-lead-to-sheet-and-email.json > /dev/null && echo OK` first if you want to check the file.
2. **Minute 1–2:** Click **Test / Execute** with the sample lead in the Try-it section below. You will see exactly what the workflow does before you connect any real account — it stays inactive until you turn it Active.

## How to use a workflow

1. In n8n, go to **Workflows → Import from file** and choose one of the `.json` files.
2. Open each node and connect it to your own account / sheet / email address. The placeholder values in the files (for example `YOUR_SHEET_ID`, `you@example.com`, `YOUR_FORM_URL`) must be replaced — they will not work as-is.
3. Click **Test** / **Execute** with sample data first. Check that the sheet row, the email, or the draft is exactly right.
4. Only then turn the workflow **Active**.

## Check a file before importing

```bash
python3 -m json.tool 01-lead-to-sheet-and-email.json > /dev/null && echo "OK — valid JSON"
```

Each file has 4 nodes, is set to inactive (`"active": false`), and all of its connections point to nodes that exist in the same file — so it imports cleanly and does nothing until you connect your accounts and turn it Active.

## Try it — example (Workflow 1)

1. Import `01-lead-to-sheet-and-email.json`.
2. Connect the sheet node to a test spreadsheet and the email node to your own email.
3. Send a test lead: Name `Test Person`, Email `test@example.com`, Message `Hi, I'd like a quote`.
4. Check: one new row appears in the sheet, and one email arrives for you. If either is wrong, fix the mapping before you turn it Active.

## Workflow 1 — New form / lead → Google Sheet + email notification

**File:** `01-lead-to-sheet-and-email.json`
**What it does:** When a new lead comes in from your form, it adds one row to your Google Sheet, then sends you an email so you know about it straight away.

**Setup:**
- Replace the webhook / form trigger with your own form tool (n8n Form Trigger, Google Forms, Typeform, or a webhook from your website).
- In the Google Sheets node, choose your own spreadsheet and sheet, and map the fields: Name, Email, Phone, Message, Date.
- In the email node, set the "To" address to your own email, and the subject to something like `New lead: [Name]`.
- Test with a fake lead first. Check the sheet row appears once, and only once.

**Honest limits:** This is a starter template. It does not deduplicate leads, does not validate email addresses, and does not check for spam. Add those steps yourself if you need them.

## Workflow 2 — New order → invoice draft email

**File:** `02-order-to-invoice-draft.json`
**What it does:** When a new order comes in, it builds an invoice draft email (order number, customer, items, total, due date) and sends it to you as a draft to check — it does **not** send the invoice to the customer automatically.

**Setup:**
- Replace the order trigger with your own order source (a webhook from your shop, a new row in a sheet, or a manual trigger for testing).
- Set the amounts, currency, due date, and your business details in the "Build invoice draft" node. Check the totals by hand on the first few orders.
- In the email node, set the "To" address to your own email. The draft goes to you, not the customer.
- Test with a sample order. Check the total, the items, and the due date before you rely on it.

**Honest limits:** This is a draft helper, not accounting software. It does not check stock, does not take payment, and does not replace your invoices or tax records. Always check the numbers before you send an invoice to a customer.

## Workflow 3 — New email enquiry → spreadsheet log + auto-reply draft

**File:** `03-enquiry-to-log-and-auto-reply.json`
**What it does:** When a new enquiry email arrives, it logs it to a spreadsheet (date, sender, subject, summary), then creates an auto-reply draft for you to check and send.

**Setup:**
- Connect the email trigger to your own inbox (Gmail / IMAP). Use a filter or label for enquiries only, so newsletters and spam do not get logged.
- In the spreadsheet node, choose your own sheet and map: Date, From, Subject, Summary.
- In the auto-reply node, set the reply text to your own words, your business name, and your reply timeframe. The draft is for you to check — do not set it to send automatically until you have tested it.
- Test with a sample enquiry email. Check the log row and read the draft reply out loud before you use it live.

**Honest limits:** This is a starter template. It does not understand the enquiry, does not answer questions, and does not know your prices or availability. A human must check and send the reply. Do not let it reply automatically to customers without testing it first.

## Honest limits — whole pack

- These are starter templates, not finished systems. You must connect them to your own accounts, replace every placeholder, and test with sample data first.
- You need your own n8n instance and your own API credentials. Nothing in this pack includes access to n8n, Google, or any email provider.
- n8n, Google Sheets, and your email provider may change their features. If a node looks different in your version of n8n, follow n8n's own documentation for that node.
- No guarantee of any kind. Test everything with sample data before you turn a workflow Active. Do not use a workflow with real customer data until you have checked what it does.
- This pack is for your own business use. You may use the workflows in your own business, but do not resell the pack itself as your own work.

**US$49 one-off.**

## Speed — quicker response time

- **Import in under 2 minutes.** Each workflow is one small JSON file with 4 nodes — import it, test it with sample data, and you can see it work before connecting any real account.
- Running speed then depends on n8n and the services you connect (Google Sheets, Gmail), not on this pack.
- Speed here means fast to import and test — not a claim to be faster than ChatGPT, Grok, or any big platform.

## How Xgo compares with the big platforms — honestly

- **Simple:** single-file or standard-library code a buyer can read, edit, and run on their own computer. No hidden service, no black box, no 100-file install.
- **Offline demo, no subscription:** the demo runs with no account, no API key, and no internet connection. One-off price, no monthly fee, no per-message bill.
- **Yours to keep:** the files are the buyer's to run and change. No account to be locked out of, no platform change that takes a feature away overnight.
- **Honest limits, in writing:** every pack says what it does not do.

We do **not** claim to outperform Grok / xAI, OpenAI, or any big platform on capability, speed, or scale. They are far bigger systems, built by far bigger teams. Xgo wins on being small, simple, readable, cheap, and yours.

## Google Gemini (1.3.2)

**What Gemini can do:** Google's Gemini models (for example `gemini-3.8-flash`) understand text and images, handle long documents, and answer fast through the Gemini API. You use your own API key from Google AI Studio — see `GEMINI.md` for the exact endpoint, model, and setup.

**Gemini 3 models (Dec 2026):** default `gemini-3.8-flash` — 1,048,576-token context, up to 64,000 tokens of output, multimodal text/image/audio/video input, $0.75/$3.75 per 1M tokens intro, rising to $1.50/$7.50 after 31 Dec 2026. Pro option `gemini-3-pro` — $1.25/$5.00 per 1M tokens, 2M context for paid customers. Gemini 3 Flash Preview — $0.50/$3.00, 1M context.

No Gemini 5 exists as of Dec 2026 — latest is Gemini 3.8 Flash / Gemini 3 Pro. Updated Dec 2026.

**What this product does with it:** Optional upgrade: add an HTTP Request node to any of the 3 workflows that calls Gemini's `generateContent` endpoint — for example, to draft the customer reply in workflow 03 or summarise an enquiry before it is logged. Put your key in n8n's credentials, never in the workflow JSON. The workflows work as-is without Gemini.

**Honest limits:** This product does not beat Gemini on raw capability, model size, or scale — Gemini is Google's model, and this starter simply gives you a simple way to use it. Gemini needs internet, your own key, and Google's usage terms (which may include charges). The product still works fully offline without Gemini. Gemini can get things wrong, so check its answers before acting on them. What Xgo offers instead is honest and simple: a one-off price, no subscription, no account needed, and a starter made to help people.

## Future-proofing (v1.3.2 — Dec 2026)

- **Version:** 1.3.2.
- **New in 1.3.2:** Gemini 3 models — default `gemini-3.8-flash`, pro option `gemini-3-pro` — see `GEMINI.md`; version bump only, no price change. Python tools print it with `--version`; HTML products carry it in this README and in a comment at the top of the file.
- **How to run it:** Import a workflow JSON into your own n8n instance — see README. Run the demo first after any change — if the demo works, the product works.
- **How to update it:** Edit the files in this folder, re-run the demo / checks above, then re-zip the folder. Keep the price and the honest limits in this README the same unless you deliberately change them.
- **If a platform changes its API:** If n8n changes a node name or field, open the workflow in n8n, let n8n flag the outdated node, and re-save it. The JSON files are plain n8n exports — no code of ours depends on a fixed n8n version.
- **No API keys included:** No key, token, password or account is included in this product. Any live connection needs the buyer's own key/token, kept in an environment variable or in their own config file — never in the code, and never shared.
- **What stays working:** The offline demo needs nothing from the internet and no account, so it keeps working even if a platform, a model provider or a browser changes. That is the part to re-test first.
