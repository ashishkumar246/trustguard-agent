def calculate_trust_score(agent):
    breakdown = {}

    # 1. Identity
    if agent["onchain_identity"]:
        breakdown["identity"] = 20
    else:
        breakdown["identity"] = 0

    # 2. Age
    if agent["age_months"] > 24:
        breakdown["age"] = 10
    elif agent["age_months"] > 12:
        breakdown["age"] = 7
    else:
        breakdown["age"] = 3

    # 3. Interaction history
    success = agent["successful_interactions"]
    failure = agent["failed_interactions"]

    history_score = min(success // 10, 15)
    failure_penalty = min(failure * 2, 10)
    breakdown["interaction_history"] = history_score - failure_penalty

    # 4. Reputation
    breakdown["reputation"] = int(agent["reputation_rating"] * 4)

    # 5. Attestations
    breakdown["attestations"] = min(agent["attestations"] * 3, 15)

    # 6. Decentralization
    if agent["decentralization_level"] == "high":
        breakdown["decentralization"] = 10
    elif agent["decentralization_level"] == "medium":
        breakdown["decentralization"] = 5
    else:
        breakdown["decentralization"] = 0

    # 7. Risk flags
    breakdown["risk_penalty"] = -(agent["risk_flags"] * 5)

    total_score = sum(breakdown.values())
    total_score = max(total_score, 0)

    return total_score, breakdown