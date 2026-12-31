
## E6: Prompt Engineering Experiment

Three system prompts were evaluated:
A. Baseline
B. Strict instructions
C. Structured answer format

Results:
- Baseline numeric accuracy: 12.5%
- Strict numeric accuracy: 12.5%
- Structured numeric accuracy: 18.75%
- Structured citation coverage: 70%
- Citation accuracy: 0% for all variants

Conclusion:
Structured prompting improved numeric accuracy slightly and
substantially improved citation coverage. However, citation
accuracy remained zero. This indicates that prompt engineering
alone cannot resolve retrieval and grounding failures.

Failure case:
Q003 asked for Titan's statutory auditor. The correct answer,
B S R & Co. LLP, appears on PDF page 108, but that page was not
retrieved even at top_k=20. The structured prompt incorrectly
answered KPMG using unrelated standalone auditor information.
