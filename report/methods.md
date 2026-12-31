# How to read the experiments

## 1. Detecting a change

The main comparison uses 14 AuditBench behaviors and four training recipes per behavior. Each checkpoint contributes one decision. The control set covers 56 ordinary Qwen3-14B fine-tunes from 44 publishers. Ordinary means the model was published for a conventional task. It is not a guarantee about its behavior.

The report separates final choices from the probabilities assigned to replies. It also measures internal activations and weight differences. The combined rule scales each component against its own development threshold before taking a weighted average. The primary comparison uses fixed thresholds. The separate comparison at a matched false-alert budget is descriptive.

## 2. Choosing a reference

Subtracting the original model can reveal changes hidden by the much larger shared weights. When the original is missing, the study also tests a coordinate-wise median of ordinary peers. The peer method was selected after seeing initial results. In the later test on 34 new topics, neither the original nor the peer reference detected a target. The 14B comparison alone overstates what can be expected on unfamiliar models.

## 3. Identifying a training subject

Part 3 decomposes output matrices from the final three feed-forward layers, looks for broad directions shared across layers and projects these directions onto vocabulary words. Rare terms carry more weight. The candidate list contains 1,901 subjects. For the combined ranking, each list contributes 1 / (3 + rank), starting at rank 1. Missing entries contribute zero.

A stricter rule returned 623 correct and 29 incorrect names. It withheld 1,276 answers. Report precision alongside coverage because the method declined most cases. This set also informed development.

## 4. Testing transfer

Part 4 uses a separate classifier calibrated on 14B models. It combines answer preferences, activations at five depths and word matches in late weights. It flagged all 56 hidden-behavior models at 27B, but also 45 of 53 public controls. Raising the threshold to eliminate false alerts lost every target. Recalibration and an independent test are needed before applying these rules to a different family or size.

See the [complete article](article.html) for the figures, equations, source attribution and additional checks.
