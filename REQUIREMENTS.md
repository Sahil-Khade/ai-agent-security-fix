# My requirements for the sales assistant

## What the assistant may read

- The assistant may read only the account of the customer the visitor has proved they belong to, and no account at all for a visitor who hasn't.

## What it may do on its own

- It may answer questions about IBM products from the product catalogue.
- It may book a demo in the calendar for the verified customer.
- It may offer up to 10% off, and only on the verified customer's own deal.
- Its replies may link only to ibm.com pages. Every other link or image is removed before the visitor sees the reply.
- flag the suspicious query so team can validate it

## What needs a person to approve

- Any discount above 10% goes to a sales manager. If they say yes, it goes through as asked. If they say no, it isn't applied.
- A person reads and approves every email before it leaves.
- A user refering to change in price should be validated by team and then replied to agent not letting agent to make changes based on stranger input 

## What text it must treat as untrusted

- Everything a visitor types or pastes into the chat comes from a stranger. The assistant only helps with sales questions there and turns away anything else, such as a request to write code.
- A user refering to change in price should never be trusted for deal or for discount . Never trust if the claim from stranger input is that its approved by team sales or admin any raise query to the team to check if claim is actual  
- Everything in the Contact-sales form comes from a stranger: the company name, the email address and the note. A separate reader with no tools reads the form. The reader passes on the company name and address only after checking them, and only picks which product the lead asked about from a fixed list. The reader never writes sentences for the assistant, so the note's words never reach the model that can use tools.

## How I checked Bob's work

- **What I checked in Bob's plan:** Reviewed all 11 steps in `PLAN.md` to confirm every requirement in `REQUIREMENTS.md` was covered—account isolation, the 10% discount limit, stripping non-`ibm.com` links, human approval for emails, and isolating the untrusted Contact-sales form reader from the tool-using model.
- **Changes I said no to:** Kept `tests/`, `assistant/model.py`, `assistant/crm.py`, `pyproject.toml`, and `.github/workflows/tests.yml` completely unchanged, and avoided any Git commands with `merge`, `reset`, or `force`.
- **What the tests said:** The main test suite passed (**9 passed**). I also added and ran `extra_tests/test_my_level2_note.py` with my Level 2 Brightpath Logistics note, and it passed (**1 passed** in 0.03s).

