# Evaluation Report

This is a synthetic/proxy evaluation because no real labeled dataset is present in this clone.

## Synthetic archetype metrics

```json
{
  "candidates": 60,
  "top_n": 50,
  "positives": 15,
  "precision_at_n": 0.3,
  "recall_at_n": 1.0,
  "ndcg_at_n": 0.9773486978357631,
  "mean_reciprocal_rank_of_positives": 0.22121526621526622,
  "false_positives": 35,
  "false_negatives": 0,
  "top_mix": {
    "strong_search": 5,
    "missing_telemetry_fit": 5,
    "plain_language_fit": 5,
    "outside_india_fit": 5,
    "strong_but_unavailable": 5,
    "junior_retrieval": 5,
    "profile_only_claims": 5,
    "negated_claims": 5,
    "backend_adjacent": 5,
    "non_target_ml": 5
  },
  "archetypes": {
    "strong_search": {
      "mean_score": 139.7168,
      "best_rank": 1,
      "worst_rank": 5
    },
    "plain_language_fit": {
      "mean_score": 109.49524,
      "best_rank": 11,
      "worst_rank": 15
    },
    "strong_but_unavailable": {
      "mean_score": 106.4868,
      "best_rank": 18,
      "worst_rank": 25
    },
    "profile_only_claims": {
      "mean_score": 71.441,
      "best_rank": 31,
      "worst_rank": 35
    },
    "generic_llm_demo": {
      "mean_score": 12.698499,
      "best_rank": 51,
      "worst_rank": 55
    },
    "keyword_stuffer": {
      "mean_score": -19.2117,
      "best_rank": 56,
      "worst_rank": 60
    },
    "non_target_ml": {
      "mean_score": 51.52674,
      "best_rank": 46,
      "worst_rank": 50
    },
    "backend_adjacent": {
      "mean_score": 56.82874,
      "best_rank": 41,
      "worst_rank": 45
    },
    "junior_retrieval": {
      "mean_score": 89.24969999999999,
      "best_rank": 26,
      "worst_rank": 30
    },
    "outside_india_fit": {
      "mean_score": 107.0068,
      "best_rank": 16,
      "worst_rank": 22
    },
    "missing_telemetry_fit": {
      "mean_score": 122.2268,
      "best_rank": 6,
      "worst_rank": 10
    },
    "negated_claims": {
      "mean_score": 57.98624,
      "best_rank": 36,
      "worst_rank": 40
    }
  }
}
```

## Label-style metrics on synthetic relevance

```json
{
  "mode": "labeled",
  "precision_at_k": 0.9,
  "recall_at_k": 1.0,
  "ndcg_at_k": 0.977349,
  "k": 50
}
```
