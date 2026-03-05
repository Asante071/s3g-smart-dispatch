def calculate_risk(ticket):

    age_ratio = ticket["age_hours"] / ticket["sla_hours"]
    priority_weight = ticket["priority"] / 5
    impact_weight = ticket["impact"] / 10

    risk_score = (age_ratio * 40) + (priority_weight * 20) + (impact_weight * 40)

    if risk_score < 40:
        return "GREEN"
    elif risk_score < 70:
        return "AMBER"
    else:
        return "RED"