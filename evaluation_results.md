# Evaluation results (25 questions)

Change tested: chunk size. Before: 180-word chunks, top 4. After: 90-word chunks, top 8.

| Run | Correct | Easy | Hard | Not in document | Avg time (s) | Peak memory (MB) | Made up |
|---|---|---|---|---|---|---|---|
| Before | 16/25 (64%) | 6/10 | 5/10 | 5/5 | 16.8 | 1832 | 4/25 |
| After | 17/25 (68%) | 6/10 | 6/10 | 5/5 | 19.9 | 1793 | 3/25 |

One extra correct answer out of 25 is too small to call a clear improvement, and answers were about 3 seconds slower.

## Scoring rules
- Correct = 1 only if the answer gives everything the question asks for.
- Made up = 1 if the answer states a wrong fact. A non-answer (such as only a page number) or an incomplete answer is wrong but not made up.
- Timings are from one run each.

## Three worst failures
1. **Semester I credits (Q14).** Both runs said 23; the answer is 18.5. The page with the answer (25) was never retrieved. Fix: attach the semester heading to each table chunk.
2. **Semester IV core courses (Q15).** Neither run listed them; page 26 was never retrieved. Fix: same as above, plus meaning-based search alongside keyword search.
3. **Publication year (Q1).** After the change it said 2017 (the year of an AICTE council meeting); the answer is 2021. The cover page was not retrieved. Fix: always give the model the cover page as context.
