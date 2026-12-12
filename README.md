# civil-bangla-glossary

**An open, community-reviewed English ⇄ Bangla glossary for civil engineering.** Terms are written the way engineers in Bangladesh actually say and write them, with formal Bangla terms added where reviewers confirm them.

## Why this exists
Large language models and translation systems struggle with technical terms in Bangla. Recent work on Bangla technical translation (for example the BanglaSTEM corpus) covers computer science, mathematics, physics, chemistry and biology, but not civil engineering. Civil engineering Bangla is also code-mixed: people say "বীম", "কলাম", "শাটারিং", not textbook translations. This repo records that usage in a clean, machine-readable form.

## Status: v0.1 seed, **all terms are `draft`**
- About 100 terms across 9 categories.
- Every term is marked `draft` until two reviewers confirm it. Please do not treat drafts as authoritative.
- Formal Bangla (`bn_formal`) is intentionally left empty where it is unconfirmed.

## Data
`data/terms.csv`

| column | meaning |
|---|---|
| id | unique slug |
| en | English term |
| bn_common | common usage in Bangladesh (Bangla script) |
| bn_formal | formal or textbook term (optional) |
| category | materials, structures, mechanics, geotechnical, water, transportation, surveying, construction, environmental |
| status | `draft` or `reviewed` |
| notes | variants, warnings, sources |

Export for ML pipelines: `python scripts/export_jsonl.py data/terms.csv terms.jsonl --reviewed-only`

## Contribute (no coding needed)
See [CONTRIBUTING.md](CONTRIBUTING.md). Edit the CSV in your browser, open a pull request, and two reviewers confirm.

## Roadmap
- [ ] Reach 500 terms
- [ ] Add short English definitions
- [ ] Reviewed-only releases (v1.0)
- [ ] Add BNBC-related terminology
- [ ] Parallel example sentences

## License
Code: MIT. Data (`data/`): add a data license of your choice before publishing releases (CC BY 4.0 is common for glossaries).
