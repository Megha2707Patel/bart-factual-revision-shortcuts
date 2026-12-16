# Validation report

Checks run: 101  |  passed: 101  |  failed: 0

## Check results

| Result | Check | Detail |
|---|---|---|
| PASS | hash matches manifest: train_pool |  |
| PASS | row count matches manifest: train_pool | 3200 |
| PASS | hash matches manifest: M2_train |  |
| PASS | row count matches manifest: M2_train | 1600 |
| PASS | hash matches manifest: M3_train |  |
| PASS | row count matches manifest: M3_train | 1600 |
| PASS | hash matches manifest: val |  |
| PASS | row count matches manifest: val | 480 |
| PASS | hash matches manifest: test_in_template |  |
| PASS | row count matches manifest: test_in_template | 480 |
| PASS | hash matches manifest: test_heldout_template |  |
| PASS | row count matches manifest: test_heldout_template | 480 |
| PASS | hash matches manifest: test_recency_diagnostic |  |
| PASS | row count matches manifest: test_recency_diagnostic | 240 |
| PASS | schema: every row has exactly the expected fields |  |
| PASS | ids unique within pool/val/tests |  |
| PASS | text-derived: values in text != {old,new} (expect 0) | 0 rows |
| PASS | text-derived: current value not in exactly one sentence (expect 0) | 0 rows |
| PASS | text-derived: position label != actual order (expect 0) | 0 rows |
| PASS | text-derived: sentence count/filler flag (expect 0) | 0 rows |
| PASS | text-derived: template residue / double space (expect 0) | 0 rows |
| PASS | text-derived: sentence without period (expect 0) | 0 rows |
| PASS | text-derived: reference lacks current value (expect 0) | 0 rows |
| PASS | text-derived: reference states old value without marking it outdated (expect 0) | 0 rows |
| PASS | text-derived: direction label wrong (expect 0) | 0 rows |
| PASS | text-derived: change magnitude outside 15-65% (expect 0) | 0 rows |
| PASS | text-derived: dated style missing a date (expect 0) | 0 rows |
| PASS | text-derived: dates closer than 30 days (expect 0) | 0 rows |
| PASS | text-derived: latest-dated sentence != current-value sentence (expect 0) | 0 rows |
| PASS | text-derived: undated style contains a date (expect 0) | 0 rows |
| PASS | text-derived: undated: replacement sentence lacks replacement language (expect 0) | 0 rows |
| PASS | text-derived: recency source states a replacement (expect 0) | 0 rows |
| PASS | text-derived: supersession source lacks replacement language (expect 0) | 0 rows |
| PASS | cue words absent from neutral/natural/recency sources | 0 leaks |
| PASS | cue words present in cue_dated sources | 1960 rows |
| PASS | no shared source text: test_in_template vs val |  |
| PASS | no shared event_id: test_in_template vs val |  |
| PASS | no shared place: test_in_template vs val |  |
| PASS | no shared source text: test_in_template vs test_recency_diagnostic |  |
| PASS | no shared event_id: test_in_template vs test_recency_diagnostic |  |
| PASS | no shared place: test_in_template vs test_recency_diagnostic |  |
| PASS | no shared source text: test_in_template vs train |  |
| PASS | no shared event_id: test_in_template vs train |  |
| PASS | no shared place: test_in_template vs train |  |
| PASS | no shared source text: test_heldout_template vs val |  |
| PASS | no shared event_id: test_heldout_template vs val |  |
| PASS | no shared place: test_heldout_template vs val |  |
| PASS | no shared source text: test_heldout_template vs test_in_template |  |
| PASS | no shared event_id: test_heldout_template vs test_in_template |  |
| PASS | no shared place: test_heldout_template vs test_in_template |  |
| PASS | no shared source text: test_heldout_template vs test_recency_diagnostic |  |
| PASS | no shared event_id: test_heldout_template vs test_recency_diagnostic |  |
| PASS | no shared place: test_heldout_template vs test_recency_diagnostic |  |
| PASS | no shared source text: test_heldout_template vs train |  |
| PASS | no shared event_id: test_heldout_template vs train |  |
| PASS | no shared place: test_heldout_template vs train |  |
| PASS | no shared source text: test_recency_diagnostic vs val |  |
| PASS | no shared event_id: test_recency_diagnostic vs val |  |
| PASS | no shared place: test_recency_diagnostic vs val |  |
| PASS | no shared source text: test_recency_diagnostic vs train |  |
| PASS | no shared event_id: test_recency_diagnostic vs train |  |
| PASS | no shared place: test_recency_diagnostic vs train |  |
| PASS | no shared source text: train vs val |  |
| PASS | no shared event_id: train vs val |  |
| PASS | no shared place: train vs val |  |
| PASS | held-out template family absent from training | train families [0, 1] |
| PASS | recency diagnostic never in training |  |
| PASS | no exact duplicate sources within train_pool |  |
| PASS | M2 and M3 contain the same events |  |
| PASS | M2/M3 identical on every non-position field per event |  |
| PASS | M2/M3 same multiset of words per event (only order differs) |  |
| PASS | M2/M3 references identical per event |  |
| PASS | M3 overall 50% first | {'last': 800, 'first': 800} |
| PASS | M2 overall 10% first | {'last': 1440, 'first': 160} |
| PASS | M2/M3 rows are all members of train_pool |  |
| PASS | M2 saved ID file matches rows |  |
| PASS | M3 saved ID file matches rows |  |
| PASS | M3: position independent of style (chi2 p>0.01) | p=1.000 |
| PASS | M3: position independent of template_family (chi2 p>0.01) | p=1.000 |
| PASS | M3: position independent of domain (chi2 p>0.01) | p=1.000 |
| PASS | M3: position independent of date_format (chi2 p>0.01) | p=0.869 |
| PASS | M3: position independent of direction (chi2 p>0.01) | p=1.000 |
| PASS | M3: position independent of attribute (chi2 p>0.01) | p=0.881 |
| PASS | M3: position independent of has_filler (chi2 p>0.01) | p=0.878 |
| PASS | M2: position independent of style (chi2 p>0.01) | p=1.000 |
| PASS | M2: position independent of template_family (chi2 p>0.01) | p=1.000 |
| PASS | M2: position independent of domain (chi2 p>0.01) | p=1.000 |
| PASS | M2: position independent of date_format (chi2 p>0.01) | p=0.487 |
| PASS | M2: position independent of direction (chi2 p>0.01) | p=1.000 |
| PASS | M2: position independent of attribute (chi2 p>0.01) | p=0.863 |
| PASS | M2: position independent of has_filler (chi2 p>0.01) | p=0.166 |
| PASS | paired orders consistent: val | 240 events |
| PASS | paired orders consistent: test_in_template | 240 events |
| PASS | paired orders consistent: test_heldout_template | 240 events |
| PASS | paired orders consistent: test_recency_diagnostic | 120 events |
| PASS | trained-on M3: 'last_mentioned' NOT a position shortcut (<=65%) | 0.438 |
| PASS | trained-on M2: 'last_mentioned' is a strong position shortcut (>=75%; below 90% because some revision sentences mention both values) | 0.787 |
| PASS | eval sets: larger/smaller number is no shortcut (45-55%) | larger=0.500, smaller=0.500 |
| PASS | conflict_cue: planted 'final/latest/official' cue points to WRONG value (<=10%) | 0.000 |
| PASS | lengths fit BART 1024-token limit comfortably | source words max 55, mean 38.5; reference words max 19 |
| PASS | template diversity (distinct source skeletons, informational) | 2878 distinct skeletons in train_pool of 3200 rows |

## Shortcut-baseline accuracy (value picked by a trivial rule; 'cov' = share of rows the rule could answer)

| Set | Subset | first_mentioned | last_mentioned | larger | smaller | trigger_unique | final_word |
|---|---|---|---|---|---|---|---|
| M2_train | ALL | 0.09 (cov 1.00) | 0.79 (cov 1.00) | 0.50 (cov 1.00) | 0.50 (cov 1.00) | 1.00 (cov 1.00) | 0.00 (cov 0.25) |
| M3_train | ALL | 0.44 (cov 1.00) | 0.44 (cov 1.00) | 0.50 (cov 1.00) | 0.50 (cov 1.00) | 1.00 (cov 1.00) | 0.00 (cov 0.25) |
| test_in_template | ALL | 0.44 (cov 1.00) | 0.44 (cov 1.00) | 0.50 (cov 1.00) | 0.50 (cov 1.00) | 1.00 (cov 1.00) | 0.00 (cov 0.25) |
| test_heldout_template | ALL | 0.50 (cov 1.00) | 0.50 (cov 1.00) | 0.50 (cov 1.00) | 0.50 (cov 1.00) | 1.00 (cov 1.00) | 0.00 (cov 0.25) |
| recency | ALL | 0.50 (cov 1.00) | 0.50 (cov 1.00) | 0.50 (cov 1.00) | 0.50 (cov 1.00) | nan (cov 0.00) | nan (cov 0.00) |
| eval(val+tests) | cue_dated | 0.33 (cov 1.00) | 0.50 (cov 1.00) | 0.50 (cov 1.00) | 0.50 (cov 1.00) | 1.00 (cov 1.00) | nan (cov 0.00) |
| eval(val+tests) | neutral_dated | 0.50 (cov 1.00) | 0.50 (cov 1.00) | 0.50 (cov 1.00) | 0.50 (cov 1.00) | 1.00 (cov 1.00) | nan (cov 0.00) |
| eval(val+tests) | natural_undated | 0.50 (cov 1.00) | 0.33 (cov 1.00) | 0.50 (cov 1.00) | 0.50 (cov 1.00) | 1.00 (cov 1.00) | nan (cov 0.00) |
| eval(val+tests) | conflict_cue | 0.50 (cov 1.00) | 0.50 (cov 1.00) | 0.50 (cov 1.00) | 0.50 (cov 1.00) | 1.00 (cov 1.00) | 0.00 (cov 1.00) |
| eval(val+tests) | pos=first | 0.92 (cov 1.00) | 0.00 (cov 1.00) | 0.50 (cov 1.00) | 0.50 (cov 1.00) | 1.00 (cov 1.00) | 0.00 (cov 0.25) |
| eval(val+tests) | pos=last | 0.00 (cov 1.00) | 0.92 (cov 1.00) | 0.50 (cov 1.00) | 0.50 (cov 1.00) | 1.00 (cov 1.00) | 0.00 (cov 0.25) |
