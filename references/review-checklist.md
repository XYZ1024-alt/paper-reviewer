# Review Checklist — Domain-Specific Criteria

Use this reference when reviewing papers outside core CS/ML, or when a deeper check is needed.

---

## All Fields — Universal Checks

- [ ] The abstract accurately describes what the paper does
- [ ] The introduction motivates the problem before proposing a solution
- [ ] The paper delimits its scope — what it does NOT address
- [ ] All figures/tables are referenced in the text before they appear
- [ ] The conclusion does not introduce new claims not supported by the body

---

## Computer Science — Machine Learning

### Model Architecture Papers
- [ ] Is the architecture motivated by a problem, or is it complexity for its own sake?
- [ ] Are parameter counts and FLOPs compared fairly against baselines?
- [ ] Is inference cost (latency, memory) reported alongside accuracy?
- [ ] Are gains explainable by increased capacity rather than architectural innovation?
- [ ] Is the architecture tested across multiple tasks, or cherry-picked for one?

### Learning Algorithm Papers
- [ ] Is the method compared against the right optimizer/algorithm for the baseline?
- [ ] Are learning rate schedules and other hyperparameters reported?
- [ ] Is sensitivity to hyperparameters studied?
- [ ] Does the method introduce new hyperparameters that need tuning?
- [ ] Are computational costs compared (wall-clock time, not just iterations)?

### Dataset / Benchmark Papers
- [ ] Is the data collection process documented and reproducible?
- [ ] Are there train/validation/test splits with clear rationale?
- [ ] Are annotation procedures described (inter-annotator agreement, qualification)?
- [ ] Does the benchmark test what it claims to test?
- [ ] Are there contamination concerns with existing pre-training corpora?

### NLP-Specific
- [ ] Are prompt/instruction templates reported verbatim?
- [ ] For generation tasks: are human evaluations properly blinded?
- [ ] For multilingual claims: are languages specified and diverse?
- [ ] Is the evaluation metric appropriate (e.g., BLEU limitations acknowledged)?
- [ ] Are statistical significance tests used for pairwise comparison?

### Vision-Specific
- [ ] Are input resolutions reported and consistent across comparisons?
- [ ] Are data augmentations specified?
- [ ] Is pre-training data (if used) disclosed and its overlap with test data checked?
- [ ] For generative models: is FID computed with consistent settings?

### Reinforcement Learning
- [ ] Are results averaged over enough random seeds (≥5, ideally ≥10)?
- [ ] Are hyperparameters tuned per-method or shared?
- [ ] Are evaluation episodes distinct from training environments?
- [ ] Is the performance metric appropriate (cumulative reward vs. success rate)?
- [ ] Are walls-clock and sample complexity both reported?

---

## Computer Science — Systems

- [ ] Are hardware specifications fully reported (CPU, GPU, RAM, disk)?
- [ ] Are software versions (OS, libraries, compilers) listed?
- [ ] Is the workload representative of real-world usage?
- [ ] Are cold-start and warm-start performance distinguished?
- [ ] Is resource utilization (CPU, memory, I/O) reported, not just latency/throughput?
- [ ] Are comparisons made at equal resource budgets?

---

## Computer Science — Theory / Algorithms

- [ ] Are all theorems stated with precise conditions?
- [ ] Are proofs complete, or are steps hand-waved?
- [ ] Is asymptotic analysis accompanied by constant-factor discussion if relevant?
- [ ] Are lower bounds or impossibility results provided?
- [ ] Are assumptions (e.g., random oracle, i.i.d.) realistic for the problem?
- [ ] Is the algorithm's practical relevance discussed honestly?

---

## Computer Science — Security / Privacy

- [ ] Is the threat model explicitly defined?
- [ ] Are the attacker's capabilities and limitations stated?
- [ ] Are security guarantees proven, or merely empirically tested?
- [ ] Is differential privacy budget (ε, δ) reported and justified?
- [ ] Are side-channel or physical attacks considered if relevant?

---

## Natural Sciences (Physics, Chemistry, Biology)

- [ ] Are sample sizes justified (power analysis)?
- [ ] Are control experiments included?
- [ ] Are measurement errors quantified and propagated?
- [ ] Is the experimental protocol described in enough detail to replicate?
- [ ] Are reagents/equipment specified with manufacturer and catalog numbers?
- [ ] Are statistical tests appropriate for the data distribution?
- [ ] Is the distinction between correlation and causation maintained?
- [ ] Are negative results reported or omitted?

---

## Social Sciences / Economics

- [ ] Is the identification strategy clearly stated?
- [ ] Are confounding variables addressed?
- [ ] Is the sample representative of the population being studied?
- [ ] Are survey instruments provided in full (appendix or supplement)?
- [ ] Is there evidence of p-hacking or HARKing (hypothesizing after results are known)?
- [ ] Are effect sizes reported alongside p-values?
- [ ] Are pre-registration or pre-analysis plans mentioned?
- [ ] Is the generalizability of findings discussed honestly?

---

## Medicine / Clinical Research

- [ ] Is the trial registered (ClinicalTrials.gov or equivalent)?
- [ ] Is randomization properly described?
- [ ] Is blinding (single, double) specified and maintained?
- [ ] Are inclusion/exclusion criteria clear?
- [ ] Are adverse events reported?
- [ ] Is the statistical analysis plan pre-specified?
- [ ] Are dropouts and missing data handled appropriately (intention-to-treat)?
- [ ] Is the conflict of interest statement complete?

---

## Engineering

- [ ] Are safety margins and failure modes discussed?
- [ ] Are the test conditions representative of real-world deployment?
- [ ] Is the measurement apparatus calibrated, with calibration data reported?
- [ ] Are tolerances and manufacturing variability considered?
- [ ] Is the improvement over existing engineering practice quantified in meaningful units?

---

## Statistical Pitfalls — All Fields

Watch for these regardless of domain:

- **p-hacking**: Multiple comparisons without correction (Bonferroni, Holm, FDR)
- **HARKing**: Hypothesizing After Results are Known — presenting exploratory findings as confirmatory
- **Low power**: Small sample sizes that can't reliably detect the claimed effect
- **Circular analysis**: Using the same data for exploration and confirmation
- **Survivorship bias**: Only reporting configurations/models/datasets that worked
- **Snooping**: Test set used during method development
- **Gardens of forking paths**: Many reasonable analytic choices, only the one producing significance is reported
- **Confounding**: Unmeasured variable explains both cause and effect
- **Simpson's paradox**: Trend appears in subgroups but reverses when combined
- **Base rate neglect**: Impressive-sounding accuracy on a heavily imbalanced dataset

---

## Reproducibility Checklist — Expanded

### Code & Data
- [ ] Code repository URL provided and accessible
- [ ] README with installation and reproduction instructions
- [ ] Dependency versions pinned (requirements.txt, environment.yml, Dockerfile)
- [ ] Pre-trained model weights available (if applicable)
- [ ] Dataset download link or generation script provided
- [ ] Data preprocessing steps fully described
- [ ] Train/validation/test split procedure documented (random seed, stratification)

### Compute
- [ ] GPU/TPU model and count specified
- [ ] Training time (wall-clock) reported
- [ ] Memory requirements reported
- [ ] Approximate energy consumption or CO2 equivalent (optional but encouraged)

### Documentation
- [ ] All hyperparameters listed in a single table
- [ ] Random seeds for all stochastic operations specified
- [ ] Evaluation protocol described unambiguously
- [ ] Error bars / confidence intervals on all main results
