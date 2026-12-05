# Offline architecture explorer

Follow an illustrative Calculus I classroom from professor setup to enrollment, questions and practice. The explorer connects those interactions to the logical architecture, product requirements, proposed acceptance tests and original engineering plan. It is a self-contained case-study interface, not the original application or a live AI service.

## Generate and inspect

After verifying the approved source bytes, use standard-library Python 3.10+ from the repository root:

```bash
python3 -B tools/build_explorer.py --output ../classroom-explorer.html
python3 -B tools/test_explorer.py
```

Open the generated HTML in a browser. It is self-contained and deterministic, with no external dependencies, remote requests, model calls or persistence. The output must be outside the reviewed source tree; only the two separately reviewed, digest-pinned PNG captures are included as binary source evidence.

## Interaction model

- Architecture: select a component to see its responsibility in Calculus I, its directional data flows and associated product requirements.
- Journeys: walk through professor setup, empty-class creation, student enrollment, course Q&A and concept practice. The example includes a question about constant functions, three derivative exercises and selectable retry/progression feedback.
- Requirements: search and filter the 18 product requirements by actor; expand dependencies, expected behavior and source references, or jump to related acceptance scenarios.
- Validation: examine the 18 proposed acceptance scenarios, their 51 expected outcomes and four risk scenarios.
- Delivery: review the six planned workstreams, seven engineering decisions and the project lead's contribution. See [decision analysis](architecture-decisions.md) and [delivery plan](delivery.md).

The worked interactions illustrate the requirements; they are not historical model outputs or test results.

Data is embedded as escaped JSON and rendered using text nodes. A restrictive content security policy denies network connections and external assets. The interface is keyboard-operable with native controls, visible focus, headings and live result counts. The original browser review and archived captures remain in the separate certification archive. The current capture record follows.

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
| Learning journey (earlier revision) | 1440 × 1135 | 139,762 | `0cc99c53cf050dc5e130c2f7bd977e824fbeded57ba1939bccb4db3c45391f22` |
| Engineering delivery (earlier revision) | 1440 × 1299 | 174,619 | `4c73997468996631368d961704e2ea879de42371efb7b9b47eb28cba3562fa8b` |

Capture artifact 15906726657 SHA-256: `6a91ab17b78a13d2f7c0deda75b0a2e446134becf2f49dc955823e5e49335ed1`. The canonical requirements, acceptance cases, risk scenarios and graph edges are unchanged.

### Calculus I presentation revision

The current explorer and screenshots were generated from exact source commit `9c501096021d0dae2603a4b81bf7dc7b1f01c729` (tree `a0b655ad8f685f34d911e569d61f77344f7b5e5f`) in Chromium 156.0.8078.4. [Browser review run 47497059875](https://github.com/ryanrowe2/ai-classroom-assistant-architecture/actions/runs/47497059875) passed seven explorer tests, all five views at 390, 768 and 1440 pixels, the worked course Q&A, both practice feedback branches, no JavaScript errors, no external requests and no horizontal overflow in the checked views. All eight diagrams rendered. Both final PNGs and the revised diagram renders were visually inspected; five unchanged diagram captures matched the preceding reviewed capture blob identities. The generated HTML SHA-256 is `8c3b2434bd2b244349290a02864daa92012111739e59b191021695690ef827c3`.

| Current reviewed capture | Dimensions | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| [Learning journey](screenshots/journey-desktop.png) | 1440 × 1551 | 189,117 | `0886f953b0128fe806e6e70efad152c0172bc82cd941d3001f6f2f19bae49dab` |
| [Engineering delivery](screenshots/delivery-desktop.png) | 1440 × 1753 | 298,532 | `494bc3ea7d38dfdd8689fe05125e40617953199a323b19b5cb529e13e3281d29` |

The exact Git blob identities are `46597b6ecfacc49e8605007316567dd2bf9effcb` and `06a4acac9d34ddb63f2953293fb37919bf628ae9`, respectively. The two approved paths are the only published PNG exceptions; the canonical requirements, acceptance cases, risk designs and graph edge manifest remain unchanged. The earlier capture identities above remain historical records.
