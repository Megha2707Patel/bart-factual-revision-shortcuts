# BART VitaminC dataset processing — December 2, 2026

## Completed operations
- Joined the 60-row quality sample to Claude classifications using sample row number.
- Assigned operational research buckets to all 60 cases.
- Matched those 60 back to the 1,101-row cleaned pool using exact old/new sentence pairs.
- Generated Wikipedia revision-diff URLs from supplied revision IDs for subsequent independent checking.
- Kept every row as not independently verified and not yet training-eligible.

## Sample classification counts
- UPDATE_CANDIDATE: 39
- CORRECTION_CANDIDATE_VERIFY: 14
- MANUAL_REVIEW: 6
- EXCLUDE: 1

Matched sample rows in full pool: 60 of 60.
Unreviewed full-pool rows: 1041.

## Next gates before training
1. Open source revision diffs and check old/new direction and context, prioritizing correction candidates.
2. Separate evolving updates from genuine correction events; mark vandalism and ambiguous changes as excluded.
3. Ensure examples are independent and split by source page/event before creating positional variants.
4. Create identical event sets and training budgets for M2 and M3; randomize correction placement 25/75 versus 50/50.
5. Evaluate both on a shared, balanced, held-out test set.

**Do not interpret Claude `PASS` as independent verification.**
