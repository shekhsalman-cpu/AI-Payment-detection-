from src.risk_score import calculate_risk_score, get_risk_level

def get_risk_action(score):
    return get_risk_level(score)[1]

print("probability 0.82 ->", calculate_risk_score(0.82))
for s in [10, 35, 65, 80, 95, 0, 29, 30, 69, 70, 99, 100, -1, 101, None, "abc"]:
    try:
        print(repr(s), *get_risk_level(s))
    except ValueError as e:
        print(repr(s), "REJECTED:", e)
