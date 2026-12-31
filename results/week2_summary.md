# Week 2 — RAG Baseline Evaluation

## 1. Baseline retrieval performance

| Metric | Score |
|---|---:|
| Hit@1 | 0.200 |
| Hit@3 | 0.200 |
| Hit@5 | 0.250 |
| MRR | 0.210 |

## 2. Retrieval performance by question type

| Question type | Questions | Hit@1 | Hit@3 | Hit@5 | MRR |
|---|---:|---:|---:|---:|---:|
| Comparison | 4 | 0.250 | 0.250 | 0.250 | 0.250 |
| Numeric | 7 | 0.286 | 0.286 | 0.286 | 0.286 |
| Ratio | 3 | 0.000 | 0.000 | 0.000 | 0.000 |
| Text/Disclosure | 3 | 0.000 | 0.000 | 0.333 | 0.067 |
| Trap | 3 | 0.333 | 0.333 | 0.333 | 0.333 |

## 3. Answer and citation evaluation

| Metric | Score |
|---|---:|
| Numeric accuracy | 28.6% |
| Citation coverage | 0% |
| Citation accuracy | 0% |
Numeric accuracy was evaluated on the 7 numeric questions using a relative tolerance of 0.1%. The evaluation checks whether the gold numerical value appears in the generated answer.

## 4. E1 — Chunk-size experiment

The overlap was fixed at 40 words while chunk size was varied.

| Chunk size | Overlap | Hit@5 | MRR |
|---:|---:|---:|---:|
| 100 | 40 | 0.25 | 0.129 |
| 200 | 40 | 0.25 | 0.210 |
| 400 | 40 | 0.20 | 0.175 |

### Observations

- 100-word and 200-word chunks tied on Hit@5 at 0.25.
- 200-word chunks achieved the highest MRR of 0.210.
- 400-word chunks performed worst on Hit@5, with a score of 0.20.
- The 200-word configuration performed best overall and remains the baseline for further experiments.

## 5. Failure analysis

Five representative failures were examined.

| Question | What happened | Failure type | Week 1 trap |
|---|---|---|---|
| Q002 | Incorrect revenue growth calculation despite retrieving both FY25 and FY26 figures | Generation | N/A |
| Q003 | Auditor information was not retrieved | Retrieval | Trap 3 — Standalone vs Consolidated |
| Q005 | PBT was returned instead of PAT | Generation | Trap 8 — Look-alike metrics |
| Q007 | Incorrect revenue figure; gold page not retrieved | Retrieval | Trap 4 — Tables |
| Q016 | Incorrect EBITDA margin calculation despite retrieving EBITDA and revenue from operations | Generation | Trap 8 — Look-alike metrics |

*Q002 has a discrepancy between the saved baseline retrieval record and a later retrieval check, so its classification should be treated with caution. No trap number is assigned without sufficient evidence.

These failures show that the system struggles with retrieval, metric selection, numerical reasoning and answer extraction.

## 6. Overall conclusion

The baseline RAG system retrieved the exact gold page within its top five results for 25% of questions. Numeric answer accuracy was 12.5% under the conservative evaluation method, and no generated answers included explicit page citations.

The chunk-size experiment showed that 200-word chunks performed best by MRR, although their Hit@5 was the same as the 100-word configuration. Retrieval improvements alone do not solve answer extraction, numerical reasoning or citation generation.

## 7. Week 3 plan

Week 3 will focus on improving retrieval using better query formulation and testing alternative retrieval strategies. I will also investigate answer-generation prompts that enforce metric selection, units and page citations. The improved system will be evaluated against the same 20-question gold dataset to make comparisons with the baseline.
