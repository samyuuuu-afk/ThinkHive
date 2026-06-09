def compute_weight(usage_tag: str, age_tag: str, freshness_tag: str) -> float:
    weight = 1.0
    usage_map = {"Frequently Used": 0.4, "Active": 0.3, "Least Used": 0.1, "Unused": -0.2}
    age_map = {"New": 0.3, "Recent": 0.2, "Old": 0.0, "Outdated": -0.2}
    freshness_map = {"Fresh": 0.3, "Stale": 0.0, "Expired": -0.5}

    weight += usage_map.get(usage_tag, 0)
    weight += age_map.get(age_tag, 0)
    weight += freshness_map.get(freshness_tag, 0)
    return max(0.05, min(2.0, round(weight, 2)))
