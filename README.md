# AI Classroom Assistant

**System architecture · AI integration · Engineering leadership**

At Anvillent, I directed product definition, architecture and delivery of an AI-assisted classroom platform. The four-engineer team delivered a functional MVP. This case study reconstructs its architecture from requirements and planning evidence; it is not the original application source.

![Conceptual system architecture connecting professor and student experiences through a classroom platform to course materials and two AI learning modes](diagrams/system-overview.svg)

**Four implementing engineers · Two tutoring modes · 18 traceable requirements**

[Explore the architecture locally](#interactive-architecture-explorer) · [Engineering contribution](#engineering-contribution) · [Requirements traceability](#requirements-traceability-and-validation)

## Architecture overview

The reported stack was React, Python/Flask, GPT-4, AWS S3 and AWS EC2. The conceptual architecture separates identity/role checks, enrollment, course resources and tutoring orchestration. Database vendor, endpoints, model prompts, retrieval mechanism and deployment topology are unknown.

[Detailed system context and directional data flows](diagrams/system-context.svg) · [Architectural responsibilities and trust boundaries](docs/system-architecture.md)

## Engineering contribution

I scoped the first release around a complete professor-to-student learning loop, mapped workflows, prioritized dependencies, led sprint planning, and coordinated integration, QA and delivery across four engineers in India. See [engineering delivery](docs/delivery.md) and [attribution](ATTRIBUTION.md).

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

The case study analyzes seven decisions, including MVP scope, role separation, enrollment codes, authorized course context, separate tutoring modes, assessment deferral and integrated QA. The analysis examines the architectural tradeoffs and proposed controls. [Decision analysis](docs/architecture-decisions.md) · [Validation and risk](docs/validation-and-risk.md).

## Engineering delivery

![Six-week planned engineering roadmap from requirements through authentication, enrollment, resources, Q&A and integrated concept learning](diagrams/delivery-roadmap.svg)

The original six-week plan organized dependencies and scheduled integration, QA and deployment preparation. [Delivery analysis](docs/delivery.md).

## Requirements traceability and validation

| Specification inventory | Count |
| --- | ---: |
| Traceable requirements | 18 |
| Synthetic acceptance scenarios | 18 |
| Atomic proposed acceptance assertions | 51 |
| Additional prospective risk designs | 4 |

[Traceability matrix](docs/traceability.md) · [Assertion-level coverage](docs/acceptance-coverage.md) · [Synthetic scenarios](examples/synthetic-acceptance-scenarios.md) · [Risk acceptance tests](docs/risk-acceptance-tests.md). These are proposed acceptance tests.

## Interactive architecture explorer

Generate a self-contained, read-only browser experience from the reviewed specifications. Inspect components and directional connections, step through conceptual journeys, filter all requirements, inspect every acceptance assertion and risk design, and explore planned delivery and decisions. No live AI, network, original application simulation or credentials are needed.

![Architecture explorer showing the source-derived concept-practice journey and its proposed feedback step](docs/screenshots/journey-desktop.png)

*Interactive architecture explorer showing the concept-learning workflow.*

[Engineering delivery and architecture decisions](docs/screenshots/delivery-desktop.png) · [Explorer guide and capture provenance](docs/explorer.md)

Run from the repository root:

```bash
python3 -B tools/build_explorer.py --output ../classroom-explorer.html
```

Open the generated HTML in a browser. [Explorer guide](docs/explorer.md) · [Structured requirements](data/requirements.json) · [Acceptance cases](data/acceptance-cases.json) · [Graph topology](data/diagram-edges.json).

## Reproducibility and verification

The [November 15 CI run](https://github.com/ryanrowe2/ai-classroom-assistant-architecture/actions/runs/43724325199) passed 1,869 documentation assertions, 57 mutation checks and 21 release-contract tests. The [explorer revision](https://github.com/ryanrowe2/ai-classroom-assistant-architecture/pull/5) passed [documentation CI](https://github.com/ryanrowe2/ai-classroom-assistant-architecture/actions/runs/47232266109). Verify the release digest before executing its scripts.

[Release verification](docs/release-verification.md) · [Coverage matrix](docs/release-coverage-matrix.md) · [Review protocol](docs/review-protocol.md) · [Hosted workflow](.github/workflows/validate.yml) · [Manifest](release/source-manifest.json) · [Rights and reuse](RIGHTS.md) · [Claim/evidence register](docs/evidence-register.md)

## Evidence standard

- **Original evidence:** A V1/full-outcome PRD (including professor/student diagrams) and a six-week engineering plan, reviewed privately for this case study. Neither original document is redistributed here.
- **First-hand account:** I directed the work and confirmed completion of a functional MVP. The implementation was carried out by the engineering team.
- **Reconstructed material:** The architecture diagrams, interface responsibilities, quality criteria, risk controls, and acceptance scenarios are newly authored interpretations or recommendations.
- **Estimates:** The source PRD and roadmap contain conflicting planning totals; no actual engineering-hour or delivery-duration claim is made here.

[Publication safety](docs/publication-safety.md) · [Provenance](docs/provenance.md) · [Attribution](ATTRIBUTION.md)
