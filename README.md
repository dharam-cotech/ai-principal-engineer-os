# AI Principal Engineer OS

A documentation-first operating system for a long-term journey toward principal-level
AI engineering.

This repository is the durable record of that journey: the principles that guide it,
the systems used to plan and review it, the projects that provide evidence of growth,
and the resources worth returning to. It is intentionally structured as an engineering
handbook rather than a collection of disconnected notes.

The goal is not to predict every milestone up front. The goal is to maintain a clear,
reviewable system that can evolve as experience, technology, and career direction
change.

## What this repository is for

- Turn long-term career intent into traceable engineering decisions.
- Connect learning to shipped projects and observable outcomes.
- Preserve architectural reasoning, trade-offs, and lessons learned.
- Review progress on a consistent cadence without optimizing for activity alone.
- Build a body of evidence for principal-level technical leadership.

## Repository map

```text
ai-principal-engineer-os/
├── docs/
│   ├── AI_ENGINEERING_BIBLE.md
│   ├── CAREER_TARGET.md
│   ├── LEARNING_PRINCIPLES.md
│   ├── ROADMAP.md
│   └── WEEKLY_PROGRESS.md
├── projects/
│   └── README.md
├── resources/
│   └── README.md
├── templates/
│   ├── ADR_TEMPLATE.md
│   ├── DESIGN_REVIEW.md
│   └── PROJECT_TEMPLATE.md
├── CONTRIBUTING.md
└── README.md
```

### `docs/`

The canonical handbook. It contains the career destination, operating principles,
long-range planning, weekly evidence log, and the evolving body of AI engineering
judgment.

### `templates/`

Reusable starting points for project briefs, architecture decision records, and design
reviews. Templates make important context explicit and keep documentation comparable
over time.

### `projects/`

Project records and links to implementations. Each project should explain the problem,
constraints, decisions, evaluation approach, operational characteristics, and lessons
learned—not merely list technologies used.

### `resources/`

A curated index of material worth revisiting. Inclusion should be based on lasting
utility and an accompanying note about why the resource matters.

## Core documents

| Document | Purpose |
| --- | --- |
| [AI Engineering Bible](docs/AI_ENGINEERING_BIBLE.md) | Technical judgment, patterns, and operating guidance |
| [Career Target](docs/CAREER_TARGET.md) | Definition of the role, scope, and evidence being pursued |
| [Learning Principles](docs/LEARNING_PRINCIPLES.md) | Rules for choosing, practicing, and retaining what to learn |
| [Roadmap](docs/ROADMAP.md) | Outcome-oriented planning across review horizons |
| [Weekly Progress](docs/WEEKLY_PROGRESS.md) | Concise log of outcomes, evidence, decisions, and next focus |

## Operating rhythm

1. **Choose outcomes.** Use the career target and roadmap to select a small number of
   meaningful outcomes for the current horizon.
2. **Design the work.** Start substantial efforts from the
   [project template](templates/PROJECT_TEMPLATE.md). Record consequential choices with
   an [ADR](templates/ADR_TEMPLATE.md) and use the
   [design review template](templates/DESIGN_REVIEW.md) before expensive commitments.
3. **Create evidence.** Ship working systems, measurements, decisions, written
   explanations, or organizational improvements.
4. **Review weekly.** Update the progress log with outcomes and evidence, not a diary of
   hours spent.
5. **Recalibrate periodically.** Revise the roadmap when evidence changes priorities.
   Preserve the reasoning behind material changes.

## Documentation principles

- **Prefer evidence over aspiration.** Link to artifacts, measurements, and decisions.
- **Write for a future reader.** Capture context that will not be obvious six months
  later.
- **Keep one canonical source.** Link to authoritative documents instead of duplicating
  them.
- **Separate facts from hypotheses.** Label assumptions and define how they will be
  tested.
- **Record trade-offs.** A decision without constraints and alternatives is difficult
  to learn from.
- **Archive rather than erase.** Preserve useful history when direction changes.

## Getting started

1. Define the intended role and evidence in
   [CAREER_TARGET.md](docs/CAREER_TARGET.md).
2. Customize [LEARNING_PRINCIPLES.md](docs/LEARNING_PRINCIPLES.md).
3. Add only the next planning horizon to [ROADMAP.md](docs/ROADMAP.md).
4. Create the first project record from
   [PROJECT_TEMPLATE.md](templates/PROJECT_TEMPLATE.md).
5. Establish a weekly review in [WEEKLY_PROGRESS.md](docs/WEEKLY_PROGRESS.md).

## Maintenance

The handbook should change through small, reviewable commits. Material architectural
or process decisions should include their rationale. Review links and stale guidance
quarterly, and prefer concise updates over broad rewrites that discard history.

See [CONTRIBUTING.md](CONTRIBUTING.md) for naming, linking, and review conventions.
