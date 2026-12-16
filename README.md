# When the Answer Is in the Prompt
### Diagnosing Label-Based Shortcuts in BART Factual Revision Selection

Independent research manuscript and archived experimental artifacts (December 2026).

## Research question
This study audits a VitaminC-derived, labeled revision-selection task using BART. The input explicitly marks one statement **LATEST REVISION**, so a simple extractor can recover the expected output without inferring which fact is current. **The results do not demonstrate label-free temporal reasoning.**

## Main findings

| Condition | Exact matches | Rate |
|---|---:|---:|
| M1: original BART checkpoint | 0/202 | 0.00% |
| M2: position-skewed fine-tuning | 180/202 | 89.11% |
| M3: approximately balanced fine-tuning (controlled decoding) | 179/202 | 88.61% |
| FIRST extraction | 101/202 | 50.00% |
| LAST extraction | 101/202 | 50.00% |
| LATEST REVISION label extraction | 202/202 | 100.00% |

The test set consists of **101 revision cases shown in two orders (202 inputs)**. The M2/M3 paired comparison has 178 both-correct, 2 M2-only, 1 M3-only, and 21 both-incorrect rows (exact McNemar p = 1.0). These are archived outputs, not newly rerun experiments.

## Repository structure

- `manuscript.docx`: final user-supplied manuscript.
- `notebooks/`: selected baseline, M3 training, and recovery notebooks, with saved cell outputs cleared for privacy and size.
- `scripts/`: original dataset-building and validation scripts.
- `data/`: archived pilot training pairs and the 202-input test set.
- `results/`: archived model predictions and manual nonmatch audit.
- `metadata/`: selected archived reports and configuration.

## Reproducibility status

This is a **curated research artifact archive, not a verified one-command reproduction package**. Original model checkpoint weights, checkpoint hashes, full environment lockfiles, and complete run provenance are not included. The inspected M3 notebook records settings for that run, but those settings should not be assumed to apply to M2. Paths in the notebooks/scripts may refer to the original Google Colab/Drive environment and need adjustment before rerunning. The relationship between the exact M2 scored checkpoint and training file is not independently verified.

The 982-row pilot datasets are included because the inspected training notebooks load that version; they should not be confused with the earlier 1,105-row variants. The manuscript discusses both.

## Dataset provenance and redistribution

The research derives revision material from **VitaminC** (Schuster et al., NAACL 2021), based on Wikipedia revision evidence. **Dataset-derived files are not covered by any license for original code.** The original dataset's CC BY-SA 3.0 and applicable Wikipedia attribution/share-alike requirements may apply to redistributed text and adaptations. Before publishing publicly, confirm the applicable dataset license, source attribution, and whether the derived data can be shared in this form. For now, keep the repository **private** until this review is complete.

The original seven reference-paper PDFs are deliberately excluded; cite the papers rather than redistributing their PDFs.

## Limitations

Exact match penalizes valid paraphrases; only one training seed is available; no blinded human factuality evaluation was conducted; source-level leakage is not fully ruled out; decoding settings substantially affect archived M3 scores. See the manuscript for the full discussion.

## Citation

Patel, Megha Punamchand (2026). *When the Answer Is in the Prompt: Diagnosing Label-Based Shortcuts in BART Factual Revision Selection*. Independent research manuscript.

## Licensing

No license is granted for original repository code at this stage. Third-party data retains its original applicable terms. Add a code license only after selecting one, separately from dataset licensing.
