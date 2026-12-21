There was one question, on `table2-time-constants`, and I left the claims file as it was.

**Question:** should the header say the paper uses p below 1 for its penalty and leaves the value open, instead of naming p = 1 as the case the paper cites?

**Answer:** No change. The paper never gives p and never says it is below 1. Methods 1.2.2 says only "We consider l p -norm penalization in this particular formulation". It then calls the u step "a sparse recovery problem with a constrained convex optimization formulation", which is true only for p of 1 or more. "The l1 case the paper cites" means the paper's sentence that l1 penalization is typically used (Faghih, 2018). The header already lists p among the details the paper leaves open and names p = 1 as a standard choice the outcomes rest on. Picking p is a method detail for the author (Author, step 1.6). The author can keep showing p = 0.5 as an alternative and should mark the Table 2 and Figure 4 outcomes as resting on p.

I set `answered: 2026-12-21` and wrote the answer in `questions/wickramasuriya-2019.yaml`. `python tools/claims_check.py` reports 13 claims, 13 quotes and 0 problems. Nothing is committed or pushed.
