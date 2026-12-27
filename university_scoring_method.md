# How the 25 universities were scored (out of 100)

Goal: find private universities most likely to benefit from, and buy, an AI enabled campus (AI exams, AI interviews, job preparation).

| Feature | Max | Rule | Why |
|---|---|---|---|
| Need | 35 | (100 - placed %) x 0.7, capped at 35 | Lower placement means AI interview and job preparation solves a bigger problem |
| Reachability | 30 | NIRF rank 61-100: 30, 41-60: 24, 21-40: 15, 1-20: 6 | My assumption: top ranked universities are more likely to build in-house and buy slowly |
| Tech fit | 20 | Engineering-led: 20, broad university with engineering: 12 | My judgement of each institute's focus |
| Academic base | 15 | NIRF score scaled from 47 to 66 | A stronger base can adopt and pay for a new system |

## Sources
- Rank and score: NIRF 2025 University ranking, https://www.nirfindia.org/Rankings/2025/UniversityRanking.html (cross-read on https://www.nirfrank.in/rankings/nirf-university-rankings)
- Placed %: https://www.dishastars.com/nirf-ranking/university (main programme, latest year reported to NIRF)

## Limits
- The list is drawn from NIRF's top 100, so unranked universities are missing.
- "Placed %" may exclude students who went to higher studies and is not B.Tech specific. Very low values (for example Amity) should be checked.
- Existing AI tools and current vendors at each university were not checked.
