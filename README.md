# n8n Automation Starter Pack

**Price: US$49 one-off**
**By Joel Garland — Garland AI**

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

## How to use a workflow

1. In n8n, go to **Workflows → Import from file** and choose one of the `.json` files.
2. Open each node and connect it to your own account / sheet / email address. The placeholder values in the files (for example `YOUR_SHEET_ID`, `you@example.com`, `YOUR_FORM_URL`) must be replaced — they will not work as-is.
3. Click **Test** / **Execute** with sample data first. Check that the sheet row, the email, or the draft is exactly right.
4. Only then turn the workflow **Active**.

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
