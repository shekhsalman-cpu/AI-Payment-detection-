def calculate_risk_score(probability):
    if not isinstance(probability, (int, float)) or not 0 <= probability <= 1:
        raise ValueError("probability must be a number from 0 to 1")
    return round(probability * 100)

def get_risk_level(score):
    if not isinstance(score, int) or not 0 <= score <= 100:
        raise ValueError("score must be an integer from 0 to 100")
    if score < 30:
        return "LOW", "ALLOW_SIMULATION"
    if score < 70:
        return "MEDIUM", "STEP_UP_VERIFICATION"
    return "HIGH", "FLAG_FOR_REVIEW"
