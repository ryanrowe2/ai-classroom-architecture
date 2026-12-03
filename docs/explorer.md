# Offline architecture explorer

This newly authored portfolio interface reads the existing canonical requirement, acceptance, risk and graph JSON directly. It is an evidence viewer, not original application code or a live AI demonstration. Historical requirements and proposed controls are identified separately. Source documents remain private.

## Generate and inspect

After verifying the approved source bytes, use standard-library Python 3.10+ from the repository root:

```bash
python3 -B tools/build_explorer.py --output ../classroom-explorer.html
python3 -B tools/test_explorer.py
```

Open the generated HTML in a browser. It is self-contained and deterministic, with no external dependencies, remote requests, model calls or persistence. The output must be outside the reviewed source tree; the existing source-file allowlist is unchanged.

## Interaction model

- Architecture: select each component to inspect the exact reviewed directional connections and associated source locators. Component mapping and responsibilities are conceptual.
- Journeys: navigate professor creation, empty-class setup, student enrollment, Q&A and concept practice. Steps describe planned interactions, not executed application behavior.
- Requirements: search and filter the 18 canonical records; expand source, dependencies and acceptance criteria; jump directly to related scenarios.
- Validation: inspect all 18 scenarios, 51 assertions and four risk designs. None is presented as historical execution evidence.
- Delivery: review the six planned workstreams and seven retrospective design-decision summaries. See [full decision analysis](architecture-decisions.md) and [delivery plan](delivery.md).

Data is embedded as escaped JSON and rendered using text nodes. A restrictive content security policy denies network connections and external assets. The interface is keyboard-operable with native controls, visible focus, headings and live result counts. The independent browser review and screenshots belong in the separate candidate evidence package. This portfolio viewer is not a production security audit.
