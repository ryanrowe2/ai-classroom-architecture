# AI Classroom Assistant

**System architecture · AI integration · Engineering leadership**

At Anvillent, I directed product definition, architecture and delivery of an AI-assisted classroom platform. The four-engineer implementation team completed a functional MVP, as I confirmed first-hand. This case study reconstructs its architecture from requirements and planning evidence; it is not the original application source.

![Conceptual system architecture connecting professor and student experiences through a classroom platform to course materials and two AI learning modes](diagrams/system-overview.svg)

**Four implementing engineers · Two tutoring modes · 18 traceable requirements**

This retrospective portfolio case study uses original requirements and planning evidence, not historical application source, deployment evidence or executed historical QA reports. [Evidence and ownership](#evidence-standard) explains the boundaries.

[Explore the architecture locally](#interactive-architecture-explorer) · [Engineering contribution](#engineering-contribution) · [Requirements traceability](#requirements-traceability-and-validation)

## Architecture overview

The reported stack was React, Python/Flask, GPT-4, AWS S3 and AWS EC2. The conceptual architecture separates identity/role checks, enrollment, course resources and tutoring orchestration. Database vendor, endpoints, model prompts, retrieval mechanism and deployment topology are unknown.

[Detailed system context and directional data flows](diagrams/system-context.svg) · [Architectural responsibilities and trust boundaries](docs/system-architecture.md)

## Engineering contribution

I scoped the first release around a complete professor-to-student learning loop, mapped workflows, prioritized dependencies, led sprint planning, and coordinated integration, QA and delivery across four engineers in India. These responsibilities are my first-hand account, not independently attested by the PRD or timeline. The engineers wrote the application code; I did not. See [engineering delivery](docs/delivery.md) and [attribution](ATTRIBUTION.md).

## MVP at a glance

| Experience | Source-backed V1 requirements |
| --- | --- |
| Professor | Authenticate; create or reopen a class; independently manage outlines, topics, resources and join codes; optionally create an empty class |
| Student | Authenticate; validate code, join class and select tutoring mode |
| Course Q&A | Obtain relevant subject context and answer class-specific questions |
| Concept learning | Explain concepts, offer three practice problems, evaluate responses and guide retry or progression |
| Deferred | Generated lectures, direct LMS integration, interactive assessments, adaptive recommendations and voice |

Storing exam/quiz information or resources is V1 scope; interactive assessments were deferred. Downloading existing resources is explicit; on-demand assignment generation is ambiguous in the planning evidence. [Full requirements and release boundaries](docs/requirements.md).

## Classroom and AI workflows

![Professor workflow: sign in, create or open a class, independently manage content and enrollment code](diagrams/professor-overview.svg)

![Student workflow: authenticate, enroll and choose course Q&A or concept learning](diagrams/student-overview.svg)

[Detailed professor workflow](diagrams/professor-workflow.svg) · [Detailed student workflow](diagrams/student-workflow.svg) · [AI interaction and feedback](diagrams/ai-interaction.svg) · [Workflow analysis](docs/workflows.md) · [AI learning design](docs/ai-learning.md)

## Architecture decisions

The case study analyzes seven decisions, including MVP scope, role separation, enrollment codes, authorized course context, separate tutoring modes, assessment deferral and integrated QA. The tradeoffs and proposed controls are retrospective, not independently verified historical ADRs. [Decision analysis](docs/architecture-decisions.md) · [Validation and risk](docs/validation-and-risk.md).

## Engineering delivery

![Six-week planned engineering roadmap from requirements through authentication, enrollment, resources, Q&A and integrated concept learning](diagrams/delivery-roadmap.svg)

The original six-week plan organized dependencies and scheduled integration, QA and deployment preparation. My first-hand account confirms the team's functional MVP; actual effort, milestone dates and production operation are not established. [Delivery analysis](docs/delivery.md).

## Requirements traceability and validation

| Specification inventory | Count |
| --- | ---: |
| Traceable requirements | 18 |
| Synthetic acceptance scenarios | 18 |
| Atomic proposed acceptance assertions | 51 |
| Additional prospective risk designs | 4 |

[Traceability matrix](docs/traceability.md) · [Assertion-level coverage](docs/acceptance-coverage.md) · [Synthetic scenarios](examples/synthetic-acceptance-scenarios.md) · [Risk acceptance tests](docs/risk-acceptance-tests.md). All are proposed test designs, not executed historical application tests.

## Interactive architecture explorer

Generate a self-contained, read-only browser experience from the reviewed specifications. Inspect components and directional connections, step through conceptual journeys, filter all requirements, inspect every acceptance assertion and risk design, and explore planned delivery and decisions. No live AI, network, original application simulation or credentials are needed.

![Architecture explorer showing the source-derived concept-practice journey and its proposed feedback step](docs/screenshots/journey-desktop.png)

*Authentic Chromium capture of the retrospective, read-only portfolio explorer from the certified Item 14 source. This is not a historical Anvillent application screenshot or evidence of executed historical acceptance tests.*

[Engineering delivery and architecture decisions](docs/screenshots/delivery-desktop.png) · [Explorer guide and capture provenance](docs/explorer.md)

After verifying the source, run from the repository root:

```bash
python3 -B tools/build_explorer.py --output ../classroom-explorer.html
```

Open the generated HTML in a browser. [Explorer guide](docs/explorer.md) · [Structured requirements](data/requirements.json) · [Acceptance cases](data/acceptance-cases.json) · [Graph topology](data/diagram-edges.json).

## Reproducibility and verification

The original V18 engineering baseline and later public documentation revisions retain separate identities. The [November 15 main CI run](https://github.com/ryanrowe2/ai-classroom-assistant-architecture/actions/runs/43724325199) passed 1,869 documentation assertions, 57 mutation checks and 21 release-contract tests at commit `59e32c8e7957b464aa097417fbe6e2cab1c72db7`, before the presentation revision. The explorer and revised presentation were subsequently published through [PR #5](https://github.com/ryanrowe2/ai-classroom-assistant-architecture/pull/5); [post-merge documentation CI](https://github.com/ryanrowe2/ai-classroom-assistant-architecture/actions/runs/47232266109) passed at `a1fa24c56b605c96c1b05104cfd2ecacb6855707`. These are documentation and release-contract checks, not tests of the historical employer application. Verify the exact release digest before executing its scripts.

[Release verification](docs/release-verification.md) · [Coverage matrix](docs/release-coverage-matrix.md) · [Review protocol](docs/review-protocol.md) · [Hosted workflow](.github/workflows/validate.yml) · [Manifest](release/source-manifest.json) · [Rights and reuse](RIGHTS.md) · [Claim/evidence register](docs/evidence-register.md)

## Evidence standard

- **Original evidence:** A V1/full-outcome PRD (including professor/student diagrams) and a six-week engineering plan, reviewed privately for this case study. Neither original document is redistributed here.
- **First-hand account:** I directed the work and confirmed completion of a functional MVP. The original PRD and timeline do not independently establish my personal role/individual ownership; these statements are historical testimony, not an independent code or deployment audit.
- **Reconstructed material:** The architecture diagrams, interface responsibilities, quality criteria, risk controls, and acceptance scenarios are newly authored interpretations or recommendations. They do not assert undocumented implementation details.
- **Estimates:** The source PRD and roadmap contain conflicting planning totals; no actual engineering-hour or delivery-duration claim is made here.

**Publication authorization (owner-provided premise):** Employer intellectual-property and disclosure permission is treated as granted under the project owner’s express instruction on 2026-11-12. This portfolio excludes original source documents and does not assert employer endorsement. GitHub publication was subsequently authorized and completed; see the [publication-safety review](docs/publication-safety.md), [provenance](docs/provenance.md), and [attribution](ATTRIBUTION.md).
