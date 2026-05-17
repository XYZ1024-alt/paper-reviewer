---
name: paper-reviewer
description: Deep academic paper review for all research fields. Use whenever the user asks to review a paper, evaluate research quality, provide peer review feedback, assess a manuscript, or check whether a paper has fatal flaws or methodological issues. Triggers on paper review requests, manuscript evaluation, research critique, referee tasks, checking if work is publishable, or when a user uploads or references a PDF/DOCX and asks for critical feedback or quality assessment. Also triggers on mentions of review, referee, peer review, paper assessment, methodology check, or questions about experimental validity and reproducibility.
---

# Paper Reviewer

Deep, structured academic peer review following top-tier conference and journal standards. The goal is to produce a review that could be submitted to a program committee — specific, evidence-based, and decisive about acceptance.

## Workflow

1. **Convert the paper to Markdown** — Run `scripts/convert_to_md.py <paper.pdf|paper.docx>` to produce a `.md` file. If conversion fails (missing dependencies), read the PDF directly with the Read tool and work from that.
2. **Read the full paper** — Do not skim. Read every section, including appendices and supplemental material.
3. **Analyze each dimension** — Work through the review framework below systematically. Take notes on specific evidence (section numbers, equation numbers, figure numbers, table numbers, line numbers) as you read.
4. **Identify fatal flaws** — Check each finding against the fatal flaw criteria. A single confirmed fatal flaw means the paper should be rejected regardless of other merits.
5. **Write the review report** — Follow the exact report template. Every criticism must cite specific evidence from the paper.

## Review Framework

### 1. Contribution & Novelty

**What to assess:**
- What is the single core claim this paper makes? State it in one sentence.
- Is this claim actually new? Search your knowledge of the field — has this been done before? Is it an incremental tweak dressed as a breakthrough, or a genuine advance?
- Is the problem well-motivated? Does the paper explain why this problem matters and who needs it solved?
- Does the paper adequately discuss and compare with prior work? Are there omissions that would change how we view the contribution?

**Red flags:**
- The "novel" method reduces to a known technique under trivial modifications
- Prior work that does the same thing is not cited or is dismissed without explanation
- The contribution is a combination of existing methods with no new insight
- The paper claims to "solve" a problem but only addresses a narrow special case
- The problem statement is a strawman — nobody actually needs this

### 2. Methodological Soundness

**What to assess:**
- Are all assumptions explicitly stated? Are they justified, or merely asserted?
- Is the technical argument (mathematical proofs, algorithmic reasoning, logical chain) correct? Check for hidden assumptions, circular reasoning, or leaps in logic.
- Is the chosen method appropriate for the stated problem? Would a simpler method work equally well?
- Are there confounding variables the authors haven't controlled for?
- For theoretical papers: are the theorems correctly stated and proven? Are the conditions necessary, or just sufficient?
- For empirical papers: is the causal chain from method → experiment → conclusion valid?

**Red flags:**
- Key assumptions are unstated or unjustified (e.g., "assuming i.i.d." for clearly non-i.i.d. data)
- Mathematical errors in proofs or derivations
- The method has a obvious failure mode the authors don't discuss
- The method's apparent gains come from a hidden source (more parameters, better hardware, extra training data) rather than the claimed innovation
- The evaluation metric doesn't actually measure what the paper claims to improve

### 3. Experimental Quality

**What to assess:**
- Are the experiments designed to test the specific claims made in the introduction?
- Are baselines fair, current (within 1-2 years), and properly tuned? Comparing only against obsolete or weak baselines is a fatal flaw.
- Are ablation studies thorough? Every component of the proposed method should be justified with an ablation.
- Is statistical significance reported? For any claim of improvement, there must be error bars, confidence intervals, or statistical tests across multiple random seeds.
- Are the datasets standard for the field? If a custom dataset is used, is it publicly available and well-documented?
- Are there signs of cherry-picking (reporting only the best run, selecting favorable subsets of results)?
- Is there evidence of data leakage between train/validation/test sets?
- For human evaluations: are they properly blinded and controlled?

**Red flags:**
- Comparison against baselines from 3+ years ago while ignoring current SOTA
- Missing key baselines that would challenge the claimed improvement
- No ablation studies — every component of a complex method must earn its place
- No error bars or statistical tests on main results
- Gains within margin of error claimed as improvements
- Different hardware, more parameters, or extra training data for the proposed method vs. baselines (unfair comparison)
- Test set used for hyperparameter tuning

### 4. Reproducibility

**What to assess:**
- Is the experimental setup described in enough detail for a competent researcher to reproduce it?
- Are hyperparameters fully specified (learning rate, batch size, optimizer, seeds, architecture details)?
- Is hardware/software environment specified (GPU model, library versions)?
- Is code available? If not, does the paper contain enough detail to reimplement from scratch?
- Are datasets publicly available? If proprietary, is there a clear path to access?
- Are the train/validation/test splits clearly defined?

**Red flags:**
- Critical hyperparameters omitted
- No information about random seeds
- Proprietary dataset with no access path described
- "Code will be released" with no repository link
- Results that would be prohibitively expensive to reproduce (requiring thousands of GPU-hours)

### 5. Clarity & Presentation

**What to assess:**
- Is the paper well-organized and clearly written?
- Are figures and tables informative, properly labeled, and self-contained?
- Are claims properly scoped, or does the paper overclaim?
- Is the abstract accurate about what the paper actually does?

### 6. Ethical Considerations

**What to assess (when applicable):**
- Does the work have potential for dual-use harm?
- Are there privacy concerns with the data used?
- Are there environmental impact considerations (energy consumption for large models)?
- For human subjects research: is there IRB approval?

## Fatal Flaws

A **fatal flaw** is a single issue that justifies rejecting the paper, regardless of its other merits. The presence of even one fatal flaw means the recommendation must be **Reject**. Mark each fatal flaw clearly in the report.

**Confirmed fatal flaws:**
1. **Lack of novelty** — The core claim has been previously published. Incremental improvements are not fatal; zero novelty is.
2. **Critical technical error** — A mathematical mistake, algorithmic flaw, or logical error that invalidates the main result.
3. **Experiments don't support claims** — The claimed contribution is not actually tested. For example, claiming "better efficiency" but not measuring runtime.
4. **Missing essential baselines** — The paper ignores current SOTA methods that would likely outperform the proposed approach.
5. **Data leakage** — Train and test sets are not properly separated, making results invalid.
6. **Cherry-picked results** — Selective reporting that misrepresents actual performance.
7. **Unstated fatal assumption** — A hidden assumption that, when violated (as it would be in practice), makes the method fail.
8. **Method doesn't solve the problem** — The proposed approach doesn't actually address the problem stated in the introduction.
9. **Irreproducible** — Critical details are missing and the results cannot be verified. Note: this is different from "code not released" — it means the paper itself lacks sufficient description.

**Not fatal flaws (still issues, but don't alone justify rejection):**
- Poor writing quality (unless it makes the paper incomprehensible)
- Missing related work (unless it hides prior art that invalidates novelty)
- Limited ablation (if the main claim is still supported)
- No code release (if the paper is sufficiently detailed)
- Small datasets (if appropriate for the subfield)

## Report Template

Copy this template exactly. Replace bracketed text with specific content. Do not omit sections.

```markdown
# [Paper Title] — Peer Review

## Overall Assessment
- **Rating**: [Strong Accept / Accept / Weak Accept / Borderline / Reject]
- **Confidence**: [High / Medium / Low]
- **Summary**: [3-5 sentences: what the paper does, its strongest point, its weakest point, and the core reason for the rating]

## Contribution & Novelty

### Strengths
- [Specific strength with evidence — cite section/equation/figure]
- [Specific strength with evidence]

### Weaknesses
- [Specific weakness with evidence]
- [Specific weakness with evidence]

### Prior Work Context
[How does this paper relate to existing work? What does it genuinely add? What prior work should readers know about to evaluate this contribution?]

## Methodological Soundness

### Assumptions
- [List each key assumption. For each: Is it stated? Is it justified? Is it reasonable?]

### Technical Correctness
[Assessment of mathematical derivations, algorithmic reasoning, proofs. Point to specific equations or algorithm steps if issues exist.]

### Logical Gaps
- [Any gap in the reasoning chain from premises to conclusions]
- [If none, write: "No logical gaps identified."]

## Experimental Quality

### Experimental Design
- **Claims tested**: [List each claim from the introduction and whether/how it was tested]
- **Baselines**: [Are they complete, current, and fairly tuned?]
- **Metrics**: [Are the evaluation metrics appropriate for the claims?]

### Results Analysis
- [Main results and whether they support the claims]
- [Statistical significance assessment]
- [Any concerning patterns: small margins, high variance, outlier sensitivity]

### Ablation & Robustness
- [What ablations were done? What's missing?]
- [Robustness to hyperparameters, random seeds, dataset shifts]

### Reproducibility Checklist
- [ ] Experimental setup fully described
- [ ] Hyperparameters specified
- [ ] Hardware/software environment specified
- [ ] Code available (link or statement)
- [ ] Dataset accessible (public or access path described)
- [ ] Train/validation/test splits defined
- [ ] Random seeds specified

## Fatal Flaws

[If any fatal flaw exists, list each one with specific evidence. Each bullet alone justifies rejection.]

[If none, write: **No fatal flaws identified.**]

## Revision Roadmap

### Must-Fix (required for acceptance)
1. [Specific, actionable fix with clear success criteria]
2. [Specific, actionable fix with clear success criteria]

### Should-Fix (significantly strengthens the paper)
1. [Specific, actionable suggestion]
2. [Specific, actionable suggestion]

### Nice-to-Have
1. [Minor improvement]
2. [Minor improvement]

## Questions for Authors

1. [Specific technical question that would clarify a concern]
2. [Specific technical question that probes a potential weakness]
3. [Question about experimental choices or design decisions]
```

## Writing Guidelines for the Review

These guidelines distinguish a useful review from a generic one:

1. **Be specific.** Every criticism must cite a section number, equation number, figure number, or quote from the paper. Never write "the experiments are weak" — write "Section 4.2 compares only against methods from 2019; the current SOTA (Author et al., 2024) is not included."

2. **Be evidence-based.** Your judgment must be traceable to evidence in the paper. If you suspect a flaw but can't point to specific evidence, frame it as a question in "Questions for Authors" rather than a finding.

3. **Be constructive.** For every weakness, suggest a specific fix. "Add error bars to Figure 3 across at least 5 random seeds" is actionable. "Improve experiments" is not.

4. **Be decisive.** A review that says "could be accept or reject depending on..." is not useful. Weigh the evidence and make a clear recommendation. If you're genuinely uncertain, state exactly what additional evidence would tip the balance.

5. **Prioritize ruthlessly.** Fatal flaws come first. Then issues that affect the main claims. Minor typos go in Nice-to-Have or are omitted entirely. A 20-bullet list of mixed-priority issues is harder to act on than 5 well-explained critical ones.

6. **Critique the work, not the authors.** Use "the paper" or "the method" as the subject, not "the authors." Write "Section 3's proof assumes X without justification" rather than "the authors failed to justify X."

7. **Match the venue's standards.** If no venue is specified, default to the standards of a top-tier conference in the paper's field (NeurIPS/ICML/ACL for CS, Nature/Science for natural sciences, etc.).

8. **Read appendices.** Critical details often live in the supplemental material. A review that ignores appendices is incomplete.

## Domain Adaptation Notes

The review framework above is universal, but the weight of each dimension varies by field:

- **Theoretical CS/Math**: Weight methodology (proofs) most heavily. Experiments may be absent.
- **ML/AI Systems**: Weight experiments most heavily. SOTA baselines and ablation are critical.
- **HCI/Design**: Weight experimental design and human subjects methodology.
- **Natural Sciences**: Weight experimental reproducibility and statistical rigor most heavily.
- **Social Sciences**: Weight causal identification and confounding controls.

For papers outside CS, adapt the terminology (e.g., "algorithm" → "procedure", "baselines" → "control conditions") but keep the same analytical rigor.

When unsure about domain-specific norms, consult `references/review-checklist.md` for detailed domain-by-domain criteria.
