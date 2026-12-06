import math

def softmax(scores: list[float]) -> list[float]:
    max_score = max(scores)
    exps= [math.exp(s-max_score) for s in scores]
    total_sum = sum(exps)
    return [e/total_sum for e in exps]
    pass