# Offline architecture explorer

This newly authored portfolio interface reads the existing canonical requirement, acceptance, risk and graph JSON directly. It is an evidence viewer, not original application code or a live AI demonstration. Historical requirements and proposed controls are identified separately. Source documents remain private.

## Generate and inspect

After verifying the approved source bytes, use standard-library Python 3.10+ from the repository root:

```bash
python3 -B tools/build_explorer.py --output ../classroom-explorer.html
python3 -B tools/test_explorer.py
```

Open the generated HTML in a browser. It is self-contained and deterministic, with no external dependencies, remote requests, model calls or persistence. The output must be outside the reviewed source tree; only the two separately reviewed, digest-pinned PNG captures are included as binary source evidence.

## Interaction model

- Architecture: select each component to inspect the exact reviewed directional connections and associated source locators. Component mapping and responsibilities are conceptual.
- Journeys: navigate professor creation, empty-class setup, student enrollment, Q&A and concept practice. Steps describe planned interactions, not executed application behavior.
- Requirements: search and filter the 18 canonical records; expand source, dependencies and acceptance criteria; jump directly to related scenarios.
- Validation: inspect all 18 scenarios, 51 assertions and four risk designs. None is presented as historical execution evidence.
- Delivery: review the six planned workstreams and seven retrospective design-decision summaries. See [full decision analysis](architecture-decisions.md) and [delivery plan](delivery.md).

Data is embedded as escaped JSON and rendered using text nodes. A restrictive content security policy denies network connections and external assets. The interface is keyboard-operable with native controls, visible focus, headings and live result counts. The complete independent browser review and all original captures remain in the separate certification archive; the original capture evidence is retained in the archive. The current captures are listed below. This portfolio viewer is not a production security audit.

## Capture provenance

### Original capture record

The two original captures were from the Item 14 retrospective explorer, generated from the certified source tree `8518fffaf87fdab1c23407545912636c9f4261d6` (published commit `a1fa24c56b605c96c1b05104cfd2ecacb6855707`). The exact generated HTML SHA-256 is `1a86b65c26ff2a70ca3fba04140dfceb21835b11190796842117b28fb3461862`. The original local review used Chromium 144.0.7559.96 via `set_content` on the generated HTML, recorded 98 successful checks across six viewport widths and retained 15 original PNGs. Normal file-open and GitHub navigation were blocked; hosted documentation CI did not generate captures. The complete archive `classroom-final-certification.zip` has SHA-256 `552cd824b35f7e15c51c820013159f3cfbb3b4fd4e26c02fcfae8c812728f5c2` and remains separately preserved.

| Reviewed capture | Dimensions | Bytes | SHA-256 |
|---|---|---:|---|
| Learning journey (original) | 1440 × 1134 | 147,237 | `848a9cb1f38779583d63fdcf62440379314c96bf5c4bf92f9f81f4143bff98db` |
| Engineering delivery (original) | 1440 × 1337 | 181,298 | `63581aa4b926f9dfa8c36276e26355005cd13a5c33c11719f87d2520d102bcdc` |

These exact archived bytes were separately approved for inclusion in the local candidate on December 3, 2026. They show newly authored retrospective documentation, not historical application screens, live AI, deployment or executed historical acceptance tests. The other thirteen captures and original employer materials are not redistributed.

### December 4, 2026 presentation update

The revised explorer was generated from commit `eb19fabc6fbfe2ee4a977e05bd7a109e548ca4fb` and captured in Chromium 156.0.8078.4 using [GitHub Actions run 47458879216](https://github.com/ryanrowe2/ai-classroom-assistant-architecture/actions/runs/47458879216). Generated HTML SHA-256: `1f4bfdcb5f0e3f67f8e4ef753593b163537b804287368140763488127e07bfbe`. All five tabs and the two captured interactions passed browser checks, with no JavaScript errors or horizontal overflow in the two captured views. Both PNGs were visually reviewed and their exact bytes matched the downloaded archive and run logs.

| Reviewed capture | Dimensions | Bytes | SHA-256 |
|---|---|---:|---|
| [Learning journey](screenshots/journey-desktop.png) | 1440 × 1135 | 139,762 | `0cc99c53cf050dc5e130c2f7bd977e824fbeded57ba1939bccb4db3c45391f22` |
| [Engineering delivery](screenshots/delivery-desktop.png) | 1440 × 1299 | 174,619 | `4c73997468996631368d961704e2ea879de42371efb7b9b47eb28cba3562fa8b` |

Capture artifact 15906726657 SHA-256: `6a91ab17b78a13d2f7c0deda75b0a2e446134becf2f49dc955823e5e49335ed1`. The canonical requirements, acceptance cases, risk scenarios and graph edges are unchanged.
