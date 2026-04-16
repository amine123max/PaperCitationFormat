# Domain Search Templates

Use this file when the model needs to search for supporting papers and the topic is domain-specific.

## Shared Query Formula

Build each search query from four parts:

1. Core claim or method
2. Domain noun
3. Evidence target
4. Venue or source-quality hint

General pattern:

```text
"{core method or claim}" "{domain noun}" "{evidence target}" "{venue or source hint}"
```

Rotate synonyms rather than repeating one query unchanged.

## Robotics

Use when the passage discusses motion planning, SLAM, manipulation, mobile robots, marine robots, field robots, or embodied systems.

### Query Patterns

- `"{method}" robot planning performance`
- `"{method}" manipulation grasping experiment`
- `"{method}" SLAM localization mapping`
- `"{method}" marine robot control experiment`
- `site:ieeexplore.ieee.org "{topic}" robotics`

### Strong Evidence Targets

- System architecture papers
- Real-robot experiments
- Benchmark comparisons
- Field or deployment studies

### Good Venue Hints

- `IEEE Transactions on Robotics`
- `IEEE Robotics and Automation Letters`
- `Journal of Field Robotics`
- `Robotics and Autonomous Systems`

## Control Systems

Use when the passage involves stability, adaptive control, robust control, nonlinear control, model predictive control, observers, or disturbance rejection.

### Query Patterns

- `"{method}" nonlinear control stability proof`
- `"{method}" model predictive control tracking`
- `"{method}" robust control disturbance rejection`
- `"{method}" observer-based control experiment`
- `site:sciencedirect.com "{topic}" control`

### Strong Evidence Targets

- Theoretical guarantee papers
- Simulation plus hardware validation
- Comparative control studies

### Good Venue Hints

- `Automatica`
- `IEEE Transactions on Automatic Control`
- `IEEE Control Systems Letters`
- `International Journal of Control`

## Machine Learning

Use when the passage discusses optimization, representation learning, generalization, multimodal learning, reinforcement learning, or learning systems.

### Query Patterns

- `"{method}" representation learning benchmark`
- `"{method}" neural network ablation`
- `"{method}" reinforcement learning sample efficiency`
- `"{method}" generalization analysis`
- `site:arxiv.org "{topic}" machine learning`

### Strong Evidence Targets

- Benchmark leader or canonical method papers
- Ablation or scaling papers
- Survey papers only for broad background

### Good Venue Hints

- `NeurIPS`
- `ICML`
- `ICLR`
- `IEEE Transactions on Neural Networks and Learning Systems`
- `Machine Learning`

## Computer Vision

Use when the passage discusses detection, segmentation, tracking, reconstruction, remote sensing, or visual recognition.

### Query Patterns

- `"{method}" image segmentation benchmark`
- `"{method}" object detection comparison`
- `"{method}" visual tracking evaluation`
- `"{method}" remote sensing classification`
- `site:openaccess.thecvf.com "{topic}"`

### Strong Evidence Targets

- Benchmark papers
- Dataset papers
- Method-comparison papers

### Good Venue Hints

- `CVPR`
- `ICCV`
- `ECCV`
- `TPAMI`
- `IJCV`

## NLP And LLMs

Use when the passage discusses language models, reasoning, retrieval-augmented generation, summarization, translation, or dialog systems.

### Query Patterns

- `"{method}" language model evaluation`
- `"{method}" reasoning benchmark`
- `"{method}" retrieval augmented generation`
- `"{method}" summarization human evaluation`
- `site:aclanthology.org "{topic}"`

### Strong Evidence Targets

- Benchmark and leaderboard papers
- Evaluation methodology papers
- Safety or hallucination studies

### Good Venue Hints

- `ACL`
- `EMNLP`
- `NAACL`
- `TACL`
- `Findings of ACL`

## Biomedical And Health

Use when the passage discusses clinical prediction, imaging diagnosis, biosignals, epidemiology, or medical AI.

### Query Patterns

- `"{method}" clinical prediction validation`
- `"{method}" medical image diagnosis study`
- `"{method}" biosignal classification cohort`
- `"{topic}" systematic review`
- `site:pubmed.ncbi.nlm.nih.gov "{topic}"`

### Strong Evidence Targets

- Peer-reviewed studies
- Systematic reviews or meta-analyses for broad claims
- Clinical validation or external-cohort studies

### Good Venue Hints

- `PubMed`
- `The Lancet Digital Health`
- `Nature Medicine`
- `JAMA Network Open`

## Chinese Academic Writing

Use when the manuscript is in Chinese or the target style is `GB/T 7714-2015`.

### Query Patterns

- `"{中文主题}" 综述`
- `"{中文主题}" 实验 研究`
- `"{中文主题}" 方法 对比`
- `"{中文主题}" 学报`
- `"{中文主题}" DOI`

### Strong Evidence Targets

- 中文核心期刊或学报论文
- 学位论文 only when journal papers are unavailable
- 官方 DOI 或出版社页面

### Good Venue Hints

- `学报`
- `大学学报`
- `EI`
- `中文核心`

## Output Rule

When using these templates, return the final query set together with the chosen domain and a short note on why those query terms fit the claim.
