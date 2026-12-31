
# Week 2 — RAG Baseline Evaluation

## 1. Baseline retrieval performance

| Metric | Score |
|---|---:|
| Hit@1 | 0.200 |
| Hit@3 | 0.200 |
| Hit@5 | 0.250 |
| MRR | 0.210 |

## 2. Answer and citation evaluation

| Metric | Score |
|---|---:|
| Numeric accuracy | 12.5% |
| Citation coverage | 0% |
| Citation accuracy | 0% |

Numeric accuracy was measured using explicit numbers with matching units
and a tolerance of 0.5% for ₹ crore values and 0.01 percentage points
for percentage values.

## 3. E1 — Chunk-size experiment

| Chunk size | Overlap | Hit@1 | Hit@3 | Hit@5 | MRR |
|---:|---:|---:|---:|---:|---:|
| 100 | 40 | — | — | 0.25 | 0.129 |
| 200 | 40 | — | — | 0.25 | 0.210 |
| 400 | 40 | — | — | 0.20 | 0.175 |

### Observations

- 400-word chunks performed worst on Hit@5.
- 200-word chunks achieved the highest MRR, while 100 and 200 tied on Hit@5.
- 400-word chunks did not improve retrieval over the 200-word baseline.
- The 100-word and 200-word configurations both achieved Hit@5 of 0.25.
- The 200-word configuration achieved MRR of 0.210, compared with 0.129 for 100 words and 0.175 for 400 words.

The 200-word configuration performed best overall in this controlled experiment.
The 200-word configuration remains the baseline for comparison.

## 4. Failure analysis

Five representative failures were identified:

1. Q002 — Incorrect revenue growth calculation.
2. Q003 — Auditor information not retrieved.
3. Q005 — PBT returned instead of PAT.
4. Q007 — Incorrect revenue figure and gold page not retrieved.
5. Q016 — Incorrect EBITDA margin.

These examples indicate issues with retrieval, metric selection,
answer extraction and numerical reasoning.

## 5. Overall conclusion

The baseline RAG system retrieved the exact gold page within its top
five results for 25% of questions. Numeric answer accuracy was 12.5%,
and no generated answers included explicit page citations.

The chunk-size experiment showed that larger chunks improved retrieval
coverage on this dataset. However, retrieval improvements alone do not
solve answer extraction, numerical reasoning or citation generation.
Further experiments should investigate these components separately.
