# Product Spec: \<Product Name\>

**Team:** \<names\>
**Date:** \<date\>

---

## Instructions for the AI
> *Paste this section along with the rest of the document when handing it to an AI coding assistant.*

You are a software developer. Build the application described in this document.
- Build **only** the stories marked **Must** in §4. Do not add features that aren't listed.
- Use exactly the tech stack and constraints in §5: one Python file that uses Streamlit and Python's standard library, and nothing else. Do not write any HTML, CSS, or JavaScript.
- Use exactly the entities, fields, and allowed values in §6.
- Every acceptance criterion in §3 for a Must story must pass.
- Streamlit reruns the whole file after every click. Keep anything that must survive a click in the data file or in `st.session_state`.
- If something is ambiguous, choose the simplest option and list your assumptions at the end of your response.
- Put all of the code in one `.py` file that runs with `streamlit run <file name>.py` and saves its data in a JSON file in the same folder. Include brief comments.

---

## §1 Product Vision *(Week 1)*
**Problem statement:** \<1–2 sentences: what is painful today?\>

**Vision:**
FOR \<target customer\> WHO \<need or opportunity\>, THE \<product name\> IS A \<product category\> THAT \<key benefit\>. UNLIKE \<current alternative\>, OUR PRODUCT \<main difference\>.

**Out of scope** (the product will NOT):
- \<…\>
- \<…\>
- \<…\>

## §2 Users & Personas *(Week 1)*
| Persona | Description | Goal | Frustration today | Device / tech comfort |
|---------|-------------|------|-------------------|-----------------------|
| \<Name, age\> | \<role\> | | | |
| \<Name, age\> | \<role\> | | | |

## §3 User Stories *(Week 2)*
These acceptance criteria are also the test plan, so make each one checkable with a yes or no.

**US-1:** As a \<user\>, I want \<goal\> so that \<reason\>.
- *Given* \<starting situation\>, *when* \<action\>, *then* \<expected result\>.

**US-2:** As a …, I want … so that ….
- *Given* …, *when* …, *then* ….

*(at least 6 stories; every Must story needs acceptance criteria; include at least one edge case)*

## §4 Prioritized Backlog / MVP *(Week 2)*
| Priority | Story IDs |
|----------|-----------|
| **Must (MVP)** | |
| Should | |
| Could | |
| Won't (this time) | |

## §5 Architecture & Constraints *(Week 3)*
**Diagram:**
```
   Browser (client)             Streamlit app (server)
┌──────────────────────┐      ┌─────────────────────────┐
│ Presentation:        │ ───▶ │ <file name>.py          │
│ <pages, forms,       │      │  Business logic: <rules>│
│  tables>             │ ◀─── │  Data: <JSON file name> │
└──────────────────────┘      └─────────────────────────┘
```

**Tech stack:** \<e.g., Python 3.10+ and Streamlit, one `.py` file; otherwise only the standard library (`json`, `datetime`); data in a JSON file; no HTML, CSS, or JavaScript\>

**Business rules:**
- \<e.g., An item can be marked claimed only once.\>

**Trade-off:** We chose \<X\>, which means \<Y\>.

**Constraints** (measurable):
- \<e.g., data is still there after stopping the app and starting it again\>
- \<e.g., nothing a user types or clicks ever shows a Python error on the page\>
- \<…\>

## §6 Data Model *(Week 3)*
**Entity: \<Name\>**
| Field | Type | Required? | Allowed values / rules | Example |
|-------|------|-----------|------------------------|---------|
| | | | | |

## §7 Screens *(Week 3)*
A screen is one page of the app: what it shows, its boxes and buttons, and what happens after each click.

**Screen 1: \<Name, e.g., Browse items\>**
- Shows: …
- Boxes and buttons: \<label\> → \<what happens when it's used\>
- Bad input: the message it shows when something is blank or invalid
- Empty state: what it shows when there's no data yet

## §8 Retrospective *(Week 3)*
- What went well:
- What we'd do differently:
- One thing we'll try next time:
