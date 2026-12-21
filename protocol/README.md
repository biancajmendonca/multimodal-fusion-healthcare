# Multimodal Data Fusion in Healthcare: A Systematic Mapping of Architectures, Strategies, and Challenges

Protocol, codebook and calibration registers for the systematic mapping.
Department of Computer Science, Centro Universitário FEI.

## Codebook in force

Version 2.1, English edition. Issued and frozen on 17 December 2026.
Identifier of record: 10.17605/OSF.IO/6CSXK

| File | Role |
|---|---|
| `codebook/codebook_v2.1_EN_2026-12-17.docx` | Version in force, applied to the re-assessment |
| `codebook/codebook_v2.0_EN_2026-12-08.docx` | Version deposited before the re-assessment began |
| `codebook/codebook_v1.0_EN_2026-11-25.docx` | Instrument applied in the original screening |

The OSF registration of 8 December 2026 (DOI 10.17605/OSF.IO/6CSXK) records
version 2.0. Version 2.1 is recorded in the same registration as a dated
amendment; the deposited file of the registration remains that of version 2.0,
and the versioned documents are held in this repository.

## Files present in this deposit

| Path | Content |
|---|---|
| `calibration/calibration_sample_40.csv` | The 40 sampled records, without expected decisions |
| `calibration/calibration_sample_seed.txt` | Sampling seed and draw parameters |
| `calibration/calibration_reconciliation_40.xlsx` | Calibration register, 40 records, with the agreement report |
| `calibration/calibration_reconciliation_40.csv` | Same register, plain text |
| `calibration/calibration_agreement.py` | Script reproducing the agreement coefficients |
| `search/strings/01_ieee_xplore.txt` | Search string as executed in IEEE Xplore |
| `search/strings/02_scopus.txt` | Search string as executed in Scopus |
| `search/strings/03_pubmed.txt` | Search string as executed in PubMed/MEDLINE |
| `search/strings/04_springerlink.txt` | Search string as executed in SpringerLink |
| `search/execution_log.csv` | Execution log, one row per database |

## Files deposited after the re-assessment

The `/screening` and `/quality` directories are deposited after the second
screening round is complete. They are withheld until then because they contain
the decisions of the first round, and making them public before the second round
would defeat the operational blinding described in Section 13.1 of the codebook.

| Directory | Content | Deposited |
|---|---|---|
| `screening/` | `decisions_round1.csv`, `decisions_round2.csv`, `screening_reconciliation.csv`, `duplicate_map.csv`, `exclusion_reasons.csv`, `code_dictionary_round1.csv` | after the second round |
| `quality/` | `quality_scores.csv` | after the quality assessment |
| `analysis/` | notebooks, source, environment, outputs, figures | after the synthesis |

Round 1 used the CE coding of the qualification chapter; `code_dictionary_round1.csv`
maps each CE code to its meaning and to the corresponding X code of v2.x, and
documents the four additional reasons recorded at full-text reading (FT1–FT4).

## Deduplication rule

Normalised DOI as primary key; normalised title where the DOI is absent or does
not match. Normalisation: lowercase, strip resolver prefixes, collapse whitespace;
titles lose punctuation and keep accents.

- 2,773 records retrieved in total
- 575 removed by normalised DOI
- 8 removed by normalised title only
- 583 removed in total, leaving 2,190 unique records

`duplicate_map.csv`, deposited with the screening files, records every removal
and the record to which it was linked.

## Record identity

`record_id` is assigned once, after deduplication, and never changes. It is the
join key between `decisions_round1.csv` and `decisions_round2.csv`. Neither file
may be renumbered, reordered or regenerated after the round begins.

## Agreement measures

- Calibration coefficient: kappa = 0.918, n = 40. Inter-rater: two reviewers,
  independent and blind.
- Coefficient between the two screening rounds: intra-rater, the same reviewer
  over two passes. It is not comparable with the calibration coefficient, and the
  two are never reported as if one confirmed the other.

## Corpus freeze date

15 June 2026. Coverage from 1 January 2020 to 15 June 2026. Four databases:
IEEE Xplore, Scopus, PubMed/MEDLINE, SpringerLink.

## Conventions

Dates are ISO 8601 (YYYY-MM-DD) in data files and DD/MM/YYYY in the prose of the
codebook. Data files are UTF-8 without BOM, comma-separated, RFC 4180 quoting.

## Cite

Mendonça, B. J., & Bergamasco, L. C. C. *Multimodal Data Fusion in Healthcare:
A Systematic Mapping of Architectures, Strategies, and Challenges* — Codebook
version 2.1. 10.17605/OSF.IO/6CSXK
