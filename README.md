# Can model weights reveal hidden behavior?

[Read the interactive report](https://samarthk2709.github.io/model-behavior-from-weights/) · [References](report/references.md) · [Methods](report/methods.md) · [Results](results/)

The [standalone HTML file](report/article.html) includes the diagrams, narration, equations and citations for offline reading. GitHub Pages serves a copy of this file as `index.html` on the `gh-pages` branch. When revising the article, update both copies.

On Qwen3-14B, the choice of reference changed the answer dramatically. Each row compares the same 56 AuditBench models with 56 ordinary fine-tunes.

| Signal | Hidden behaviors flagged | Ordinary models flagged |
| --- | ---: | ---: |
| Final answers | 19/56 | 1/56 |
| Raw weights | 1/56 | 22/56 |
| Weights relative to the original | 56/56 | 2/56 |
| Weights relative to 20 peers | 50/56 | 0/56 |
| Combined signals with the original | 53/56 | 0/56 |

**Flagging a model is easier than naming the behavior.** The combined scan with the original identified the correct behavior in 36 of 56 cases. A separate transfer test flagged 45 of 53 ordinary 27B models. Treat a flag as a lead for review. A quiet scan cannot establish safety.

## Research map

- [14B comparison](results/detection-14b.csv) contains the 12 methods in the conclusion chart. Two columns preserve the reported range of false alerts.
- [Topic identification](results/topic-identification.csv) covers 1,928 models. The subject of training and the behavior of a model are separate questions.
- [Validation](results/validation.csv) records selected cross-recipe, new-topic and 27B checks. Keep the cohorts separate.
- [Analysis](analysis/qscan/) contains selected original scoring routines for numeric observations. The acquisition module retains only local file helpers. Probes are evaluation questions.

## Check the results

Run `python3 analysis/check.py` with Python 3.10 or later. It checks all 12 rows against the article and calculates the topic metrics. The optional scoring modules use NumPy. Run `python3 analysis/test_scoring.py` with NumPy installed to check the calculations on synthetic inputs.

This snapshot preserves the research report and aggregate results. It excludes personal fine-tunes, model files, training pipelines, raw runs and private workspace notes. Repeating the original model measurements requires additional inputs outside this repository.
