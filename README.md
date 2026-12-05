# AI Classroom Assistant

**Software architecture · AI integration · Engineering leadership**

AI Classroom Assistant brings course materials and AI tutoring into one classroom. Professors organize teaching resources and invite students into their classes. Students ask course-specific questions, study concepts and work through practice problems with feedback.

At Anvillent, I led product definition, architectural direction, sprint planning and coordination of a four-engineer team that delivered a functional MVP.

**React · Python / Flask · GPT-4 · AWS S3 · AWS EC2**

![Classroom platform architecture](diagrams/system-overview.svg)

This case study reconstructs the design from the original requirements and engineering plan.

[Product experience](#product-experience) · [AI tutoring](#ai-tutoring) · [Engineering contribution](#engineering-contribution) · [Interactive explorer](#interactive-architecture-explorer)

## Product experience

Imagine a professor preparing **Calculus I: Introduction to Derivatives**. The professor creates a classroom, adds the course outline and notes on differentiation, and issues an enrollment code. A student signs in, joins Calculus I and selects one of two tutoring modes.

![Professor creates or opens a classroom and manages materials and enrollment](diagrams/professor-overview.svg)

![Student joins the classroom and selects a learning mode](diagrams/student-overview.svg)

A professor can also create an empty class and add content later. Issuing a join code and managing materials are independent operations. [Detailed workflows](docs/workflows.md).

## AI tutoring

### Course Q&A

**Student:** Why is the derivative of a constant zero?

**Course notes:** A constant function has the same value at every point.

**Illustrative answer:** The derivative measures the rate of change. Since a constant function never changes, its derivative is zero.

The design associates the student's question with the selected classroom, retrieves relevant subject data and returns an answer. Course membership determines which class materials may be used.

### Concept learning

**Topic:** The power rule — multiply by the exponent, then reduce it by one.

| Practice problem | Expected answer |
| --- | --- |
| Differentiate 2x | 2 |
| Differentiate x² | 2x |
| Differentiate 3x + 1 | 3 |

If a student answers the second question with x, the feedback can explain that the exponent 2 must multiply the expression. The student retries and then progresses after a correct answer. The original requirements specify three practice problems and feedback; this Calculus I example illustrates that learning loop.

![Q&A and concept practice interaction flow](diagrams/ai-interaction.svg)

[AI learning design](docs/ai-learning.md).

## Architecture overview

The reported stack connects the React professor and student interfaces to a Python/Flask application, GPT-4 and AWS S3, with AWS EC2 for application hosting. The logical architecture organizes responsibilities as follows:

| Component | Purpose |
| --- | --- |
| Identity and roles | Establish who is using the classroom and their permissions. |
| Classes and enrollment | Associate a professor, class code and student membership with the correct classroom. |
| Course resources | Organize teaching materials and make relevant information available to tutoring. |
| Tutor coordination | Keep a student's question or practice attempt associated with the selected class and learning mode. |
| AI service | Produce explanations, responses and practice feedback. |
| Persistence and file storage | Retain class and membership information and uploaded teaching files. |

The key engineering dependency is the classroom boundary: the professor's materials and the student's AI interaction must belong to the same authorized class. The original database vendor, retrieval mechanism, prompt design and deployment topology are not documented.

[Detailed system context](diagrams/system-context.svg) · [System architecture](docs/system-architecture.md)

## Classroom management

The first release focuses on the complete teaching-to-learning workflow.

| Professor | Student |
| --- | --- |
| Create or reopen a class | Join a class using its code |
| Organize outlines, topics and resources | Ask course-specific questions |
| Manage enrollment codes | Learn concepts and practice |
| Download existing teaching resources | Receive feedback and retry or progress |

Generated lectures, direct LMS integration, interactive assessments, adaptive recommendations and voice were deferred. Storing exam and quiz resources belongs to V1; running assessments does not. On-demand assignment generation appears in the plan but is not established as delivered.

[Product requirements](docs/requirements.md) · [Professor workflow](diagrams/professor-workflow.svg) · [Student workflow](diagrams/student-workflow.svg)

## Architecture decisions

| Decision | Engineering rationale |
| --- | --- |
| Start with one complete learning loop | Deliver value across both roles before adding large integrations. |
| Separate professor and student capabilities | Keep classroom administration and student learning focused. |
| Use class codes | Provide a straightforward enrollment path without an LMS dependency. |
| Use course materials as subject context | Make answers relevant to the professor's course. |
| Offer two tutoring modes | Give direct questions and guided practice their own interaction patterns. |
| Defer interactive assessment | Avoid adding gradebooks, attempts and assessment integrity to the first release. |
| Prioritize integration | Test the journey across identity, class membership, content and AI. |

[Decision analysis and tradeoffs](docs/architecture-decisions.md) · [Validation and risks](docs/validation-and-risk.md)

## Engineering contribution

I defined the MVP's scope and user workflows, directed the architecture, prioritized dependencies, led sprint planning and coordinated integration, QA and delivery across four engineers based in India. The team implemented the application.

The central leadership challenge was sequencing interdependent work: students needed a classroom to join, course materials needed a classroom to belong to, and tutoring needed an enrolled student's class context.

[Engineering delivery](docs/delivery.md) · [Attribution](ATTRIBUTION.md)

## Engineering delivery

![Original six-week engineering plan](diagrams/delivery-roadmap.svg)

The original plan began with scope and interface design, established identity and classroom management, then brought the student experience and AI modes together for integration and QA. Each workstream supplied the foundation for the next.

[Development plan and dependencies](docs/delivery.md)

## Interactive architecture explorer

Explore the system map, follow the Calculus I classroom through its workflows, inspect product requirements and proposed tests, and review the engineering decisions behind the development plan.

![Architecture explorer learning journey](docs/screenshots/journey-desktop.png)

[Engineering delivery view](docs/screenshots/delivery-desktop.png) · [Explorer guide](docs/explorer.md)

Generate the offline explorer from the repository root:

```bash
python3 -B tools/build_explorer.py --output ../classroom-explorer.html
```

Open the generated HTML in a browser. The explorer presents the reconstructed architecture and illustrative interactions from the specifications.

## Requirements traceability and validation

The design covers 18 product requirements, with 18 proposed acceptance scenarios, 51 assertions and four additional risk scenarios. For example, a student who joins Calculus I should receive its course context rather than another class's materials. A wrong practice answer should produce feedback and an opportunity to retry.

[Traceability matrix](docs/traceability.md) · [Acceptance coverage](docs/acceptance-coverage.md) · [Acceptance examples](examples/synthetic-acceptance-scenarios.md) · [Risk tests](docs/risk-acceptance-tests.md)

## Technical documentation

The case study is based on the privately reviewed V1/full-outcome requirements and six-week engineering plan, together with my first-hand account of the MVP. Original implementation code and employer documents are not published. The architectural analysis and proposed tests are retrospective; they do not constitute historical test results.

| Reference | Contents |
| --- | --- |
| [Evidence register](docs/evidence-register.md) · [Provenance](docs/provenance.md) | Claim sources and project boundaries |
| [Structured requirements](data/requirements.json) · [Acceptance cases](data/acceptance-cases.json) · [Graph topology](data/diagram-edges.json) | Machine-readable specifications |
| [Release verification](docs/release-verification.md) · [Coverage matrix](docs/release-coverage-matrix.md) · [Review protocol](docs/review-protocol.md) | Reproduction and verification |
| [Documentation CI](.github/workflows/validate.yml) · [Manifest](release/source-manifest.json) | Current source integrity checks |
| [Publication safety](docs/publication-safety.md) · [Rights and reuse](RIGHTS.md) · [Attribution](ATTRIBUTION.md) | Confidentiality, ownership and reuse |
