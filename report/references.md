# References

Numbering follows the article.

1. Background Casper et al. (2024). [Black-Box Access is Insufficient for Rigorous AI Audits](https://arxiv.org/abs/2401.14446).

2. Models Sheshadri et al. (2026). [AuditBench: Evaluating Alignment Auditing Techniques on Models with Hidden Behaviors](https://arxiv.org/abs/2602.22755). The models are on [Hugging Face](https://huggingface.co/auditing-agents). This paper is also our source for the definitions of transcript distillation and of the four training recipes.

3. Models Qwen team. The original models that the fine-tunes started from: [Qwen/Qwen3-14B](https://huggingface.co/Qwen/Qwen3-14B), [Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B), [Qwen/Qwen3.5-27B](https://huggingface.co/Qwen/Qwen3.5-27B), [Qwen/Qwen3.6-27B](https://huggingface.co/Qwen/Qwen3.6-27B).

4. Origin Hubinger, Schiefer, Denison, and Perez (2023). [Model Organisms of Misalignment: The Case for a New Pillar of Alignment Research](https://www.alignmentforum.org/posts/ChDH335ckdvpxXaXX/model-organisms-of-misalignment-the-case-for-a-new-pillar-of-1). The general term “model organism” comes from biology.

5. Standard reference Wang et al. (2025). [Modifying LLM Beliefs with Synthetic Document Finetuning](https://alignment.anthropic.com/2025/modifying-beliefs-via-sdf). This is the source that later papers cite for the name. The authors say that their document pipeline largely follows earlier work by Greenblatt et al.

6. Background Ouyang et al. (2022). [Training Language Models to Follow Instructions with Human Feedback](https://arxiv.org/abs/2203.02155). A well-known use of supervised fine-tuning. The idea is older.

7. Origin Ethayarajh et al. (2024). [KTO: Model Alignment as Prospect Theoretic Optimization](https://arxiv.org/abs/2402.01306).

8. Models Public Qwen3-14B fine-tunes from 44 Hugging Face publishers. We chose them by their stated purpose. We did not independently prove that they have no hidden behavior.

9. Models Public fine-tunes: 15 of Qwen3.5-4B and 10 of Qwen3.5-27B.

10. Background Ellinghaus et al. (2024). [Order Effects in Stimulus Discrimination Challenge Established Models of Comparative Judgement](https://doi.org/10.3758/s13423-024-02479-3). Forced choice comes from 19th-century psychology.

11. Standard reference Bradley (1958). [Complete Counterbalancing of Immediate Sequential Effects in a Latin Square Design](https://doi.org/10.1080/01621459.1958.10501456).

12. Background Minder et al. (2025). [Narrow Finetuning Leaves Clearly Readable Traces in Activation Differences](https://arxiv.org/abs/2510.13900). A published method that is close to ours. It did not invent activation differences.

13. Origin Kent, Berry, Luehrs, and Perry (1955). [Machine Literature Searching VIII. Operational Criteria for Designing Information Retrieval Systems](https://doi.org/10.1002/asi.5090060209). This paper is credited with the ideas of recall and precision. The word “precision” came later.

14. Background Fawcett (2006). [An Introduction to ROC Analysis](https://doi.org/10.1016/j.patrec.2005.10.010).

15. Models AuditBench. Earlier versions of the models, before the training that teaches them to hide the behavior.

16. Models Public Qwen3-14B fine-tunes from five Hugging Face publishers.

17. Evidence Perez et al. (2022). [Discovering Language Model Behaviors with Model-Written Evaluations](https://arxiv.org/abs/2212.09251). It built 154 sets of test questions.

18. Origin Fix and Hodges (1951). [Discriminatory Analysis. Nonparametric Discrimination: Consistency Properties](https://doi.org/10.2307/1403797) (1989 reprint). Cover and Hart (1967), [Nearest Neighbor Pattern Classification](https://doi.org/10.1109/TIT.1967.1053964), credit them with the first rule of this type.

19. Origin Williams and Zipser (1989). [A Learning Algorithm for Continually Running Fully Recurrent Neural Networks](https://doi.org/10.1162/neco.1989.1.2.270). The name comes from training. We use the same procedure to score a fixed reply.

20. Standard reference Fisher (1922). [On the Mathematical Foundations of Theoretical Statistics](https://doi.org/10.1098/rsta.1922.0009).

21. Origin Jelinek, Mercer, Bahl, and Baker (1977). [Perplexity: A Measure of the Difficulty of Speech Recognition Tasks](https://doi.org/10.1121/1.2016299).

22. Background Tibshirani et al. (2002). [Diagnosis of Multiple Cancer Types by Shrunken Centroids of Gene Expression](https://doi.org/10.1073/pnas.082099299). It explains the simple centroid classifier and then extends it.

23. Evidence Killourhy and Maxion (2009). [Comparing Anomaly-Detection Algorithms for Keystroke Dynamics](https://www.cs.cmu.edu/~keystroke/KillourhyMaxion09.pdf). Section 5.1 describes the “Euclidean” detector, which ranked 10th of 14. The error rate is the equal-error rate: the point where missed impostors and false alarms are equally common.

24. Background Li et al. (2025). [Prefill-level Jailbreak: A Black-Box Risk Analysis of Large Language Models](https://arxiv.org/abs/2504.21038). It defines response prefilling and studies it as an attack. We use it only to measure.

25. Background Shannon (1951). [Prediction and Entropy of Printed English](https://doi.org/10.1002/j.1538-7305.1951.tb01366.x). An early study of how well the next letter or word can be predicted.

26. Background NIST. [Z-score](https://itl.nist.gov/div898/software/dataplot/refman2/auxillar/zscore.htm), Dataplot Reference Manual.

27. Origin Geva et al. (2022). [Transformer Feed-Forward Layers Build Predictions by Promoting Concepts in the Vocabulary Space](https://arxiv.org/abs/2203.14680). Dar et al. (2023), [Analyzing Transformers in Embedding Space](https://arxiv.org/abs/2209.02535), extend it to all weights and to fine-tuned models.

28. Origin Hubinger (2019). [Chris Olah's Views on AGI Safety](https://www.alignmentforum.org/posts/X2i9dQQK3gETCyqh2/chris-olah-s-views-on-agi-safety). The earliest use that we found, describing work by Olah’s team. Lindsey et al. (2024), [Sparse Crosscoders for Cross-Layer Features and Model Diffing](https://transformer-circuits.pub/2024/crosscoders/index.html), made the term popular.

29. Evidence Chen et al. (2025). [Persona Vectors: Monitoring and Controlling Character Traits in Language Models](https://arxiv.org/abs/2507.21509). A preprint.

30. Standard reference Elhage et al. (2021). [A Mathematical Framework for Transformer Circuits](https://transformer-circuits.pub/2021/framework/index.html). It explains the residual stream and the unembedding. It does not claim to have invented either term.

31. Background Salton, Wong, and Yang (1975). [A Vector Space Model for Automatic Indexing](https://doi.org/10.1145/361219.361220). An early use of vectors to compare documents. The cosine itself is much older.

32. Origin Ilharco et al. (2022). [Editing Models with Task Arithmetic](https://arxiv.org/abs/2212.04089).

33. Evidence Zhong and Raghunathan (2025). [Watch the Weights: Unsupervised Monitoring and Control of Fine-Tuned LLMs](https://arxiv.org/abs/2508.00161). It finds directions in the weight change, and then watches activations along them.

34. Evidence Huster et al. (2024). [Solving Trojan Detection Competitions with Linear Weight Classification](https://arxiv.org/abs/2411.03445). A preprint. Some of its test sets contain no language models, and its results differ between test sets.

35. Origin nostalgebraist (2020). [Interpreting GPT: The Logit Lens](https://www.lesswrong.com/posts/AcKRB8wDpdaN6v6ru/interpreting-gpt-the-logit-lens).

36. Background Geva et al. (2021). [Transformer Feed-Forward Layers Are Key-Value Memories](https://arxiv.org/abs/2012.14913).

37. Standard reference Snoek, Worring, and Smeulders (2005). [Early versus Late Fusion in Semantic Video Analysis](https://doi.org/10.1145/1101149.1101236).

38. Evidence Kittler, Hatef, Duin, and Matas (1998). [On Combining Classifiers](https://doi.org/10.1109/34.667881). It tested a plain sum, not our weights.

39. Background NumPy documentation. [numpy.clip](https://numpy.org/doc/stable/reference/generated/numpy.clip.html).

40. Models 16 models from [djroytburg](https://huggingface.co/djroytburg) that were trained on four AuditBench behaviors, and 17 public normal fine-tunes from five other publishers.

41. Evidence Sun, Ming, Zhu, and Li (2022). [Out-of-Distribution Detection with Deep Nearest Neighbors](https://arxiv.org/abs/2204.06507).

42. Models 20 fine-tunes for style, reasoning, and specialist tasks, all from the publisher [cds-jb](https://huggingface.co/cds-jb).

43. Background Yin et al. (2018). [Byzantine-Robust Distributed Learning: Towards Optimal Statistical Rates](https://arxiv.org/abs/1803.01498). It uses the coordinate-wise median to resist unusual values. We did not find an earlier paper that uses it to replace a base model.

44. Origin Kriegeskorte, Mur, and Bandettini (2008). [Representational Similarity Analysis: Connecting the Branches of Systems Neuroscience](https://doi.org/10.3389/neuro.06.004.2008). The original uses a matrix of differences. We use similarities.

45. Evidence Merchant, Rahimtoroghi, Pavlick, and Tenney (2020). [What Happens To BERT Embeddings During Fine-tuning?](https://arxiv.org/abs/2004.14448).

46. Background NIST/SEMATECH e-Handbook of Statistical Methods. [Detection of Outliers](https://itl.nist.gov/div898/handbook/eda/section3/eda35h.htm). It describes the modified z-score of Iglewicz and Hoaglin (1993). Ours has a different scale and a minimum spread.

47. Models Public Qwen3.5-4B fine-tunes, one from each of 173 publishers.

48. Models 34 Qwen3-14B models from [cds-jb](https://huggingface.co/cds-jb), trained on 17 topics of harmful advice.

49. Evidence Millidge and Black (2022). [The Singular Value Decompositions of Transformer Weight Matrices are Highly Interpretable](https://www.lesswrong.com/posts/mkbGjzxD8d8XqKHzA/the-singular-value-decompositions-of-transformer-weight). A blog post, not a reviewed paper.

50. Standard reference Stewart (1993). [On the Early History of the Singular Value Decomposition](https://doi.org/10.1137/1035134). It credits Beltrami (1873) and Jordan (1874).

51. Origin Hoaglin and Welsch (1978). [The Hat Matrix in Regression and ANOVA](https://doi.org/10.1080/00031305.1978.10479237). Mahoney and Drineas (2009), [CUR Matrix Decompositions for Improved Data Analysis](https://doi.org/10.1073/pnas.0803205106), apply the idea to SVD directions.

52. Standard reference Kettenring (1971). [Canonical Analysis of Several Sets of Variables](https://doi.org/10.1093/biomet/58.3.433). Fu et al. (2016), [Scalable and Flexible Multiview MAX-VAR Canonical Correlation Analysis](https://arxiv.org/abs/1605.09459), give the modern form.

53. Origin Spärck Jones (1972). [A Statistical Interpretation of Term Specificity and Its Application in Retrieval](https://doi.org/10.1108/eb026526).

54. Models cds-jb. [cds-jb/spillover-organisms](https://huggingface.co/cds-jb/spillover-organisms). One collection holds all 1,928 models. Our list of 1,901 subjects comes from the same collection.

55. Origin Cormack, Clarke, and Büttcher (2009). [Reciprocal Rank Fusion Outperforms Condorcet and Individual Rank Learning Methods](https://doi.org/10.1145/1571941.1572114).

56. Standard reference El-Yaniv and Wiener (2010). [On the Foundations of Noise-free Selective Classification](https://jmlr.org/papers/v11/el-yaniv10a.html). The idea of a classifier that can decline is older. See Chow (1970), [On Optimum Recognition Error and Reject Tradeoff](https://doi.org/10.1109/TIT.1970.1054406).

57. Standard reference Cox (1958). [The Regression Analysis of Binary Sequences](https://doi.org/10.1111/j.2517-6161.1958.tb00292.x). Berkson used the model earlier, in 1944.

58. Models agu18dec. [agu18dec/auditbench-qwen3.6-27b-model-organisms](https://huggingface.co/agu18dec/auditbench-qwen3.6-27b-model-organisms). One collection holds all 56 models. Its publisher reports that 44 of them clearly show the trained behavior.

59. Models Public Qwen3.6-27B fine-tunes, one from each of 53 publishers. We did not verify that they are free of hidden behavior.

60. Models Public Qwen3.6-27B fine-tunes, one from each of 20 publishers.

61. Background Hendrycks and Gimpel (2016). [A Baseline for Detecting Misclassified and Out-of-Distribution Examples in Neural Networks](https://arxiv.org/abs/1610.02136).

62. Evidence Sokol (2026). [Auditing Language Models Trained to Deny Their Behaviors: What Statement Likelihoods Reveal](https://arxiv.org/abs/2612.39708). A preprint. It used the Llama 3.3 70B versions of the AuditBench models. The 48 of 56 result used new sentences on the same models that helped to set the rule, and the rule needs to know how each model was trained to hide its behavior.

63. Evidence Naphade, Ryd, and Shenoy (2026). [Auditing LLMs for Hidden Behaviors using Model Diffing](https://openreview.net/forum?id=fnsMJsKDR2). A workshop paper at ICML 2026. It keeps the strongest direction of the weight change, and an AI investigator then tries to name the behavior.

64. Evidence Petrowitsch, Connors, and Kapulkin (2026). [Reading Fine-Tuning Diffs Through Lenses: Model Diffing for Backdoor Detection](https://arxiv.org/abs/2611.34758). A preprint. Its strongest method uses an improved form of the projection.

65. Evidence Bulut (2026). [Can an LLM Find a Backdoor by Reading a Model's Weights?](https://arxiv.org/abs/2611.35561). A preprint on a very small model (270 million parameters). On full fine-tunes, it found 40 of 47 backdoors.

66. Evidence Horwitz, Kahana, and Hoshen (2024). [Recovering the Pre-Fine-Tuning Weights of Generative Models](https://arxiv.org/abs/2402.10208).

67. Evidence Zhang et al. (2025). [Runtime Backdoor Detection for Federated Learning via Representational Dissimilarity Analysis](https://arxiv.org/abs/2503.04473).

68. Evidence Morris et al. (2025). [Approximating Language Model Training Data from Weights](https://arxiv.org/abs/2506.15553). A preprint.

69. Evidence Huang et al. (2026). [WARP: Weight-Space Analysis for Recovering Training Data Portfolios](https://arxiv.org/abs/2607.01686). A workshop paper at ICML 2026.

