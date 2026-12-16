# Product Spec: Cafe Meal Rater App

**Team:** Zach, Christian, Micheal, Luke 
**Date:** 2026-11-11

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
**Problem statement:** The Cafe at OBU prepares meals for the students on campus. Sometimes these meals are good, and sometimes, these meals are not good. There is not a good place
to write suggestions or reviews about the food.

**Vision:**
FOR OBU students WHO want to rate their cafe meals, THE Cafe Meal Rater IS AN Anonymous survey app THAT gives a place for students to voice their opinion about the cafe. UNLIKE the chalkboard or cleanliness iPad in the cafe, OUR PRODUCT provides an easy and accessible way to review cafe meals

**Out of scope** (the product will NOT):
- Be a place for the owners of the cafe to run their business out of 
- Allow profanity
- Do things that are not involved in a rating system app 

## §2 Users & Personas *(Week 1)*
| Persona | Description | Goal | Frustration today | Device / tech comfort |
|---------|-------------|------|-------------------|-----------------------|
| Jake, 20 | Junior Computer Science Major | Wants to help improve the food in the cafe | t bugs Jake, how bad and inconsistent the food in the cafe is | It is an app, so Jake can use it on his phone or computer |
| Emma, 19 | Freshman Business Major | Wants to provide a place to review cafe meals outside of the chalkboard in the cafe | It bugs her how hard it is to talk about how bad the food is | She will use this app on her phone |

## §3 User Stories *(Week 2)*
These acceptance criteria are also the test plan, so make each one checkable with a yes or no.

**US-1:** As a college student, I want to have a place to talk about and rate cafe food so that we can bring awareness to the need for improvement
- *Given* \<starting situation\>, *when* \<action\>, *then* \<expected result\>.

**US-2:** As a Professor, I want to have a place to talk about the cafe so that the students can have a better dining experience
- *Given* …, *when* …, *then* ….

**US-3:** As a cafe worker, I want to be able to see what the students think about the environment, so that the workers can improve the atmosphere

**US-4:** As a cafe Chef, I want to be able to see how the food tastes according to the students, so that we can cook better meals for them

**US-5:** As a student (or anyone), I want an app that can quickly report an issue or concern, so that the cafe can be a clean and safe environment

**US-6:** As a prospective student, I want to be able to see how the food is throughout the year, so that I get an accurate idea about the cafe

**US-7:** As a parent of a student, I want to see what kind of food my kids are eating, so that I can be sure they are maintaining a healthy diet

**US-8:** As a student who cares about future meals, I want a place to leave ideas for future meals in the cafe that all can see, so that everyone knows what is wanted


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
