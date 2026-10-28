# Foundations of Software Development (3-Week Version)

A condensed version of the 4-week unit for three 50-minute class meetings, still with no homework. Teams build a Product Spec, and the unit ends with each team handing its spec to an AI and testing the web app it writes on their own laptops.

If you're also teaching the [AI & LLMs unit](../ai-for-software-development/README.md), see the six-session plan.

## What Changed from the 4-Week Version
| 4-week | 3-week |
|--------|--------|
| Week 3 Architecture and Week 4 Deployment are separate | Combined into Week 3 with a shorter lecture |
| Separate sections for non-functional requirements and the test plan | NFRs go under §5 Constraints. The acceptance criteria in §3 serve as the test plan. |
| Paper wireframes | Short text descriptions of each page; wireframes optional |
| Spec review swap | Dropped |
| Sprint review: every team builds and tests (15 min) | Same, in 13 min |

## Learning Objectives
Students will be able to:
1. Compare waterfall and agile development and name the main parts of Scrum.
2. Write a product vision and describe target users.
3. Write user stories with testable acceptance criteria and prioritize an MVP.
4. Sketch a simple architecture and data model.
5. Explain testing, CI/CD, and deployment at a basic level.
6. Write a specification clear enough for an AI to build from.

## Schedule
| Week | Topic | Spec sections completed |
|------|-------|-------------------------|
| 1 | [Agile, Scrum & the Product Vision](week-1.md) | §1 Product Vision, §2 Personas |
| 2 | [Requirements: User Stories & the MVP](week-2.md) | §3 User Stories, §4 Prioritized Backlog / MVP |
| 3 | [Architecture, Deployment & the AI Handoff](week-3.md) | §5 Architecture & Constraints, §6 Data Model, §7 Screens, AI build and test, §8 Retrospective |

## Files
| File | Purpose |
|------|---------|
| [product-spec-template.md](product-spec-template.md) | 3-week template with 8 sections |
| ../example-spec.md | Finished example spec. Its §8 non-functional requirements are good examples of measurable §5 constraints; skip its §9. |
| [week-1.md](week-1.md), [week-2.md](week-2.md), [week-3.md](week-3.md) | Instructor plans |
| [../streamlit-setup.md](../streamlit-setup.md) | Student laptop setup for Streamlit, done during Week 1 team work |

Teams, project ideas, roles, materials, and the "keeping work in class" practices are the same as in the 4-week README. Students need laptops with Streamlit for Week 3, and one laptop per team needs an AI chat tool.

## Assessment (suggested)
| Item | Weight |
|------|--------|
| Weekly exit tickets (3) | 20% |
| Weekly section check-ins | 30% |
| Final Product Spec (rubric below) | 50% |

### Final Product Spec Rubric (32 pts)
| Criterion | 4 – Excellent | 2 – Developing | 0 – Missing |
|-----------|---------------|----------------|-------------|
| Vision & users (§1–2) | Clear vision; out-of-scope list; 2+ believable personas | Vague, or 1 persona | Missing |
| User stories (§3) | 6+ stories in correct format; Must stories have testable acceptance criteria | Criteria vague | Missing |
| Prioritization / MVP (§4) | MoSCoW applied; MVP is small and makes sense | Everything is a "Must" | Missing |
| Architecture & constraints (§5) | Diagram, tech stack, trade-off, 3+ measurable constraints | Partial | Missing |
| Data model (§6) | Entities, fields, types, allowed values; matches the stories | Partial | Missing |
| Screens (§7) | Every MVP screen described: what it shows, its boxes and buttons, bad input, empty state | Some screens | Missing |
| Clarity for AI | No undefined terms; another team could build it | Some ambiguity | Unclear |
| Teamwork & retrospective (§8) | Roles rotated; specific retrospective | Generic | Missing |
