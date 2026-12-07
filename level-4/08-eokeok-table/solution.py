from math import isqrt


def solution(e, starts):
    counts = [0] * (e + 1)
    for small in range(1, isqrt(e) + 1):
        counts[small * small] += 1
        for value in range(small * (small + 1), e + 1, small):
            counts[value] += 2

    best_from = [0] * (e + 1)
    best = e
    for value in range(e, 0, -1):
        if counts[value] >= counts[best]:
            best = value
        best_from[value] = best

    answer = []
    for start in starts:
        answer.append(best_from[start])
    return answer
