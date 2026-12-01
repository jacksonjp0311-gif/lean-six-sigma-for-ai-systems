# LEAN SIX SIGMA FOR AI SYSTEMS
## Statistical Process Control, Reliability, and Evidence-Gated Improvement

**James Paul Jackson | v0.1.0 | November 30, 2026**

A research white paper translating established quality methods into AI evaluation. The central thesis distinguishes statistical stability, specification conformance, comparative improvement, and lifecycle utility.

Start with **Lean_Six_Sigma_for_AI_Systems_v0.1.0.pdf** for the typeset paper or **paper.md** for the editable source. This package is a methodological synthesis and documentary audit, not an externally peer-reviewed or empirically validated standard.

| Item | Purpose |
|---|---|
| paper.md | Complete manuscript, figures, case studies, references |
| Lean_Six_Sigma_for_AI_Systems_v0.1.0.pdf | Typeset academic reading copy |
| MATHEMATICAL_AUDIT.md | Formula-by-formula assumptions and source refinements |
| SOURCE_REGISTER.md | Immutable source identities, retrieval scope, limitations |
| CLAIMS.csv | Claim-to-evidence mapping and verification boundaries |
| REPRODUCIBILITY_PROTOCOL.md | Operational protocol and next research stage |
| figures/ | Reproducible PNG and SVG figures, explicitly synthetic |
| results/ | Computed synthetic examples and validation receipt |
| sources/ | Retrieved author-project documents and metadata; original attribution/terms retained |
| scripts/ | Reproduction, PDF generation, checksum validation |
| MANIFEST.json | SHA-256 of packaged files; excludes itself |
| CHANGELOG.md | Version history and correction policy |
| requirements.txt | Reproduction dependencies |

## Reproduce

From this directory, install dependencies in an isolated environment if needed, then run:

```sh
python scripts/reproduce.py
python scripts/build_pdf.py
python scripts/verify_package.py
```

The PDF builder uses Windows Times New Roman and Arial from C:/Windows/Fonts. On another system, adjust its FONT path and font filenames to metrically suitable installed TrueType fonts. Numeric reproduction does not need those fonts. Figure rendering may vary bytewise with plotting/font versions; numerical checks use explicit tolerances.

Checksums validate the original delivery. Rebuilding a PDF can change metadata and byte hashes, so verify the received package before rebuilding. No bit-for-bit PDF rebuild is claimed. The included results describe this preparation run only.

The repository case-study measurements are source-reported. Their training jobs, public-release checks, raw-log recounts, and independent-review claims were not rerun end to end here. Original URLs and immutable revisions are preserved, along with an explicit reproduction path where supplied by the source.

## Attribution

Authorship: James Paul Jackson. Prepared with AI assistance. No university affiliation, certification, or external peer review is implied. This package makes no new licensing choice on behalf of the author. Third-party snapshots retain their original attribution and license conditions.
