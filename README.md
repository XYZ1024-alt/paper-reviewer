# Paper Reviewer

A [Claude Code](https://claude.ai/code) skill for deep academic paper review. Structured peer review following top-tier conference standards (NeurIPS, ICML, ACL, etc.). Outputs a professional review report that could be submitted to a program committee.

## What It Does

Reads an academic paper (PDF/DOCX) and produces a structured review covering:

| Dimension | What's Evaluated |
|-----------|-----------------|
| Contribution & Novelty | Is the core claim actually new? Or incremental work dressed as breakthrough? |
| Methodological Soundness | Are assumptions justified? Any logical gaps or technical errors? |
| Experimental Quality | Are baselines fair and current? Ablation studies? Statistical significance? |
| Reproducibility | Can a competent researcher reproduce this from the paper alone? |
| Fatal Flaws | Issues that **each independently justify rejection** |
| Revision Roadmap | Must-Fix / Should-Fix / Nice-to-Have, with specific actionable suggestions |

## Install

### Prerequisite

Install [Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview), then:

```bash
claude plugins install paper-reviewer
```

### Manual Install

Copy the entire `paper-reviewer/` directory to your Claude Code skills directory.

### Python Dependencies (for paper conversion)

The conversion script `scripts/convert_to_md.py` handles both PDF and DOCX:

```bash
# For PDF support
pip install pymupdf

# For DOCX support (optional, python-docx also works)
pip install python-docx
```

If PDF conversion fails due to missing dependencies, Claude Code's built-in `Read` tool can read PDFs directly.

## Usage

1. Place your paper (PDF or DOCX) in the working directory
2. Start Claude Code and say something like:
   - "Review this paper: my_paper.pdf"
   - "Check if this manuscript has any fatal flaws"
   - "Give me a peer review for conference submission"
   - "Evaluate the experimental design in this paper"

The skill automatically converts the paper to Markdown, reads it thoroughly, and outputs a structured review.

## Output Format

```markdown
# [Paper Title] — Peer Review

## Overall Assessment
- Rating, Confidence, Summary

## Contribution & Novelty
- Strengths, Weaknesses, Prior Work Context

## Methodological Soundness
- Assumptions, Technical Correctness, Logical Gaps

## Experimental Quality
- Design, Results Analysis, Ablation, Reproducibility Checklist

## Fatal Flaws
- Each bullet alone justifies rejection

## Revision Roadmap
- Must-Fix / Should-Fix / Nice-to-Have

## Questions for Authors
```

Every criticism cites specific evidence (section number, equation number, figure number). Every weakness comes with a concrete, actionable fix.

## Example

Input: a paper claiming SOTA on CIFAR-10 while only comparing against AlexNet (2012) and VGG (2014)

Output excerpt:
> **Fatal Flaw — Missing essential baselines:** The paper compares only against methods from 2012-2015 while claiming "state-of-the-art." Current CIFAR-10 SOTA exceeds 99% with EfficientNet and ViT. The claimed 95.7% is not competitive with any modern architecture.

## License

MIT — see [LICENSE](LICENSE)
