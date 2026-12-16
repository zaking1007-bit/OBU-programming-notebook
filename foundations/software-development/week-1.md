# Week 1 (3-Week Version): Agile, Scrum & the Product Vision

**Goal:** Students learn why agile exists and the basic Scrum vocabulary, form teams, and start their Product Spec.

**Spec sections completed today:** §1 Product Vision, §2 Personas

## Timing (50 min)
| Time | Activity |
|------|----------|
| 0:00–0:03 | Hook: "The Tree Swing" |
| 0:03–0:14 | Mini-lecture: the software life cycle, waterfall vs. agile, Agile Manifesto |
| 0:14–0:19 | Mini-lecture: Scrum in 5 minutes |
| 0:19–0:23 | Form teams, assign roles, pick a project |
| 0:23–0:46 | Team work: §1 Product Vision, §2 Personas |
| 0:46–0:50 | Exit ticket |

## 0:00 – Hook (3 min)
Show the "tree swing" cartoon and ask where it went wrong. Point: *most software failures are communication failures.* In three weeks, an AI will be the next panel in the cartoon.

## 0:03 – Life Cycle, Waterfall vs. Agile (11 min)
Use the talking points from the 4-week Week 1 ("The Software Development Life Cycle"), with one addition. When you list the six phases, spend an extra minute on **deployment and maintenance**, because Week 3 covers them only briefly:
- **Deployment** gets software to real users. Software usually lives in three copies:
  - **development**: your laptop
  - **test/staging**: a practice copy for final checks
  - **production**: what real users use
- **Maintenance** (bug fixes, updates, new features) often costs more than the first release.

Include the Agile Manifesto and the 1-minute pair question: *"Working software over comprehensive documentation." Is our spec a contradiction?*

## 0:14 – Scrum in 5 Minutes (5 min)
Same as the 4-week Week 1 ("Scrum in 5 Minutes"): the roles, artifacts, and events. Tie it to the course: our class is a *Scrum-inspired classroom simulation*, not real Scrum. Each class stands in for a sprint (real sprints usually run 1–4 weeks and end with working software), and Week 3 ends with a sprint review (the AI build) and a retrospective. Product Owner and Scrum Master are Scrum roles; Scribe is a classroom job.

## 0:19 – Teams and Project (4 min)
Teams of 3–4, with weekly rotating roles: Product Owner, Scrum Master, Scribe, Developer(s). Pick from the idea list. Instructor approves it: **small, a Streamlit web app written in Python, no logins.**

## 0:23 – Team Work (23 min)
Show example-spec.md §1–2 as a model (2 min).

**§1 Product Vision (10 min)**
- Problem statement (1–2 sentences)
- Moore's vision statement (FOR … WHO … THE … IS A … THAT … UNLIKE … OUR PRODUCT …)
- **Out of scope:** at least 3 things the product will *not* do

**§2 Personas (10 min)**
At least 2 personas, each with name, age, role, goal, frustration, and device/tech comfort. Push on vague answers: *"Students" is not a persona.*

### Laptop check (during team work, no extra class time)
Everyone runs the app on their own laptop in Week 3, so set it up today. While the team works, each student, one at a time, follows [Streamlit setup](../streamlit-setup.md): check Python, run the install (it downloads while you keep working), and run the `hello.py` test app. The Scrum Master tells the instructor about anyone who is stuck before class ends, so there's a week to fix it. Students whose laptops can't install it pair with a teammate.

## 0:46 – Exit Ticket (4 min)
1. Name one difference between waterfall and agile.
2. What does the Product Owner do?
3. What is the difference between the development and production environments?

**Scribe check:** the instructor initials §1–2.
