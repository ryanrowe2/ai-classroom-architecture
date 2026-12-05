# Release verification and reproducibility

## Trust boundary

This portfolio certifies **one exact, reviewed ZIP artifact** using an SHA-256 digest published separately from the archive. It does **not** certify arbitrary ZIP containers or implement its own ZIP/Git parser. Changing one byte anywhere in the archive, including invisible metadata or trailing bytes, changes the digest and requires a newly reviewed release certificate. Never execute Python contained in an unverified archive.

The source tree has a single `release/source-manifest.json` recording every approved file's SHA-256. The manifest itself is anchored by a **second SHA-256 published outside the ZIP**. The portable `tools/verify_sources.py` can compare an extracted tree with that independently supplied manifest digest. Its Git mode uses direct enumeration and SHA-256 hashing of every **physical working file** before executing Git. Git mode separately runs sanitized, read-only `git fsck`, `git rev-parse`, `git ls-tree` and `git cat-file` commands to verify committed blobs. Git status, index flags, ignore rules, fsmonitor and inherited Git helper settings are not trusted to represent worktree content. It can optionally compare a separately pinned Git tree OID.

## Verify without running repository code

1. Obtain the ZIP SHA-256 from the separately supplied release certificate through a trusted channel; it is not a value read from the ZIP itself.
2. Run `sha256sum ai-classroom-assistant-architecture-v18.zip` (or `shasum -a 256` on macOS; `Get-FileHash` on Windows) and compare it to that certificate.
3. Only after the digest matches, extract the exact ZIP to a clean folder. Read `README.md` and run `python3 tools/check_docs.py --strict-release` if desired.

To verify a separate source tree, invoke an independently obtained copy of `tools/verify_sources.py` with `--root /path/to/checkout --manifest-sha256 <published-manifest-digest>`. Add `--git` for a committed Git checkout and optionally `--tree-oid <published-tree-oid>`. This is a distinct verification mode from bytewise ZIP identity. Every working file must match its approved SHA-256 exactly; `.gitattributes` enforces LF checkouts even if `core.autocrlf=true`. A worktree with manually changed line endings is rejected until restored to the reviewed bytes.

**Certified public engineering baseline:** `106217234a84f0c4e4a9a2bcc25f08cbdce6c02e`, independently read from GitHub. Public publication and branch protection are complete. [Hosted documentation CI](https://github.com/ryanrowe2/ai-classroom-assistant-architecture/actions/runs/43324730803) passed for that exact commit. Later documentation changes carry new Git and manifest identities and do not replace the historical V18 archive identity.

## Rebuild deterministically

The source is standard-library Python plus Graphviz for diagram renderability checks. From the reviewed source directory:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_docs.py --strict-release
PYTHONDONTWRITEBYTECODE=1 python3 tools/test_check_docs.py
PYTHONDONTWRITEBYTECODE=1 python3 tools/test_release_contract.py
python3 tools/build_release.py --output ../ai-classroom-assistant-architecture-v18.zip
sha256sum ../ai-classroom-assistant-architecture-v18.zip release/source-manifest.json
```

The builder requires all approved paths and hashes to match. It writes sorted, **Stored** ZIP entries with fixed timestamps and permissions; independent rebuilds from identical files produce identical bytes. A new reviewed revision requires an explicit `--refresh-manifest` operation and a new external digest; it cannot silently preserve the old release identity. No checksum computed by the packaged code is itself an independent trust anchor.

## Hosted checks

`.github/workflows/validate.yml` runs documentation QA, mutation tests, and the release-contract tests on a declared `ubuntu-24.04` runner with Python 3.12. It installs Graphviz and reports the actual version. DOT validation checks rendering and directed graph topology, not renderer-specific pixel bytes. [Hosted execution](https://github.com/ryanrowe2/ai-classroom-assistant-architecture/actions/runs/43324730803) completed successfully on certified baseline `106217234a84f0c4e4a9a2bcc25f08cbdce6c02e`. This verifies the documentation and release contract, not the historical application implementation.

## Scope limitations

- Source and ZIP hashes verify identity to an independently trusted approval record. They do **not** prove historical application behavior or employer rights.
- Git mode additionally checks physical files, directory inventory, symlinks and safe file modes. It isolates read-only Git plumbing calls from inherited configuration and never relies on `git status`; it does not claim to audit every possible `.git` internal entry.
- A ZIP of the same source files made with different compression/metadata is **not** the certified ZIP; it must be treated as a different artifact. Use Git-tree verification for GitHub-generated archives instead of a homegrown ZIP compatibility parser.
- The original application code, deployment environment and historical acceptance-test evidence are unavailable. Tests in this repository concern the documentation and release contract only.

See [release threat and coverage matrix](release-coverage-matrix.md) and [publication safety review](publication-safety.md).

## Later public documentation baseline

Main commit `59e32c8e7957b464aa097417fbe6e2cab1c72db7` (tree `b279b456f4b5f3761784afc6de94e08e50b32a7b`) passed [hosted run 43724325199](https://github.com/ryanrowe2/ai-classroom-assistant-architecture/actions/runs/43724325199): 1,869 documentation assertions, 57 mutation rejections and 21 release-contract tests. This is historical evidence for that exact commit, not hosted certification of the later presentation revision. The November 15 baseline's manifest SHA-256 was `61ff314f0bf88611118da34760508692cc92fd644de037f67ea093eb8277c6b6`. The presentation revision was subsequently published through [PR #5](https://github.com/ryanrowe2/ai-classroom-assistant-architecture/pull/5), and [post-merge documentation CI run 47232266109](https://github.com/ryanrowe2/ai-classroom-assistant-architecture/actions/runs/47232266109) passed at `a1fa24c56b605c96c1b05104cfd2ecacb6855707`.

The presentation revision adds a deterministic offline explorer generator. The generated HTML is outside the certified source tree; its separate digest belongs in the candidate review record. Run `python3 -B tools/test_explorer.py` after independent source verification. The original V18 archive identity remains unchanged.

## Reviewed visual-evidence candidate

The later Item 17/18 documentation candidate adds only the two digest-pinned PNG captures described in [explorer capture provenance](explorer.md#capture-provenance) and narrowly scoped packaging and verification checks. A new source manifest and external digest are required; neither the historical V18 archive nor Item 14 certification identities are replaced. General file-type, per-file and aggregate limits, regular-file checks and text scans remain in force. Publication requires separate authorization.

## Calculus I presentation revision

The revised README, five-view explorer, eight diagrams and explanatory documentation are a new presentation of the same reviewed specifications. The original V18 archive digest and prior CI evidence remain tied to their original artifacts. See [current capture provenance](explorer.md#calculus-i-presentation-revision) for the exact browser-reviewed source commit, generated HTML digest, dimensions and two approved PNG identities. [Browser review run 47497059875](https://github.com/ryanrowe2/ai-classroom-assistant-architecture/actions/runs/47497059875) passed the seven explorer tests and responsive interaction checks. The repository's [documentation workflow](../.github/workflows/validate.yml) and source manifest provide the release checks for the current source tree.
