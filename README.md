# SWDMS – Smart Warehouse & Delivery Management System

> End-to-end software engineering of a distributed system that tracks a clothing order from the online checkout, through warehouse picking and packing, to doorstep delivery.

**Course:** Software Intensive Systems Engineering (SE322), Kinneret Academic College, 2026
**Team:** 4 Software Engineering students, 3rd year
**Scope:** Full lifecycle: User Story → Requirements → SRS → Architecture (SAD) → Design (SDD) → Testing (STD) → Code

---

## The problem

Fashion e-commerce needs fast, exact fulfilment. Weekly collections change stock all the time, warehouses are busy, and delivery routes in cities are dense. SWDMS connects four groups of people in real time:

| Actor | What they do in the system |
|---|---|
| **Customer** | Browses categories, sees live stock, orders and pays, gets delivery notifications |
| **Warehouse Manager** | Watches a live dashboard, registers incoming shipments, assigns picking tasks, validates orders |
| **Warehouse Worker (Picker)** | Gets tasks on a handheld device, follows an optimized route, scans barcodes, prints shipping labels |
| **Delivery Driver** | Follows an optimized delivery route, scans the package to confirm delivery |

## System use cases (18 SUCs)

| # | Use case | Actor |
|---|---|---|
| SUC-1 – SUC-5 | Browse categories · View real-time stock · Place order & pay · Reserve items · Sync order to cloud | Customer |
| SUC-6, 7, 9, 10, 14 | Warehouse dashboard · Register shipments · Assign & notify picking tasks · Validate order before packaging | Warehouse Manager |
| SUC-8, 11, 12, 13, 15 | Organize items · Follow optimized route · **Scan item barcode** · Update status to *Processing* · Generate shipping label | Warehouse Worker |
| SUC-16 – SUC-18 | Optimized delivery route · Scan package for delivery confirmation · Notify customer | Delivery Driver |

## Web application (code in this repo)

A full-stack implementation that covers all four roles, built with **Python 3 + Flask**, **SQLite**, **Jinja2** templates and vanilla CSS.

| Role | Implemented flows |
|---|---|
| Customer | Product catalog with stock, cart, checkout, order tracking |
| Warehouse Manager | Dashboard, order validation and status updates, picking-task assignment, incoming shipments, driver assignment, shipping-label generation |
| Warehouse Worker | Assigned picking tasks, **barcode scan** of picked items (SUC-12), warehouse view |
| Delivery Driver | Deliveries list, optimized route view, delivery confirmation (SUC-17) |

Role-based access is enforced on the server (`login_required` / `role_required` decorators), and users get in-app notifications.
`phase-2/` holds an earlier deliverable: the **Order & Inventory backend component** from the SAD, written in Python with a `tkinter` UI and a CLI demo.

```bash
pip install -r requirements.txt
python seed.py      # creates swdms.db with demo products and one demo user per role
python app.py       # http://127.0.0.1:5000
```

## Designed architecture (SAD)

- **Clients:** customer web portal, manager dashboard, Android handheld app for pickers, mobile app for drivers
- **Backend:** central cloud server with REST APIs over HTTPS (Java / Node.js)
- **Data:** relational database (PostgreSQL / MySQL) used as the single source of truth for stock, so the same item is never sold twice
- **Field devices:** barcode scanners and handhelds on warehouse Wi-Fi; GPS for routing

The SAD includes the deployment diagram, node and component tables, a component diagram, a composite structure diagram, database diagrams and sequence diagrams for every system use case.

## Design highlights (SDD)

### Problem Domain Object Model (PDOM)
![PDOM](docs/diagrams/pdom.png)

### Class diagram: `PickingScanningApp` component
Built on OO design principles, with proxy classes for external systems such as the warehouse server and the printer.
![Class diagram](docs/diagrams/class-diagram-picking-scanning-app.png)

### Object-level sequence diagram: SUC-12 *Scan Clothing Item Barcode*
![Sequence 1](docs/diagrams/sequence-suc12-scan-barcode-part1.png)
![Sequence 2](docs/diagrams/sequence-suc12-scan-barcode-part2.png)

## Testing (STD)
- **Unit tests** for every class and method, covering both successful paths and error conditions
- **Acceptance tests** for every SUC, covering the main success scenario and each alternative branch

## Documents in this repo

| Document | File |
|---|---|
| User Story (v2) | [docs/SWDMS_UserStory_v2.pdf](docs/SWDMS_UserStory_v2.pdf) |
| Software Design Document (v1) | [docs/SWDMS_SDD_v1.pdf](docs/SWDMS_SDD_v1.pdf) |

The documents are in Hebrew, as submitted for the course. The diagrams are in English.

## My contributions
- Designed the **SDD**: PDOM, class diagram for `PickingScanningApp` and the class-level sequence diagram (Enterprise Architect style)
- Wrote the **Software Testing Document**: unit and acceptance test tables
- Drew UML sequence diagrams for delivery use cases (SUC-16, SUC-17) from the SRS

## Tech & tools
Python · Flask · SQLite · Jinja2 · HTML/CSS · tkinter · UML (Enterprise Architect / Visual Paradigm) · Git & GitHub · requirements traceability (requirement → SUC → hardware node → class)
