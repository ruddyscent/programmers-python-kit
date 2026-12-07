from bisect import bisect_left
from itertools import combinations


def sum_counts(dice, chosen):
    counts = {0: 1}
    for index in chosen:
        next_counts = {}
        for total, ways in counts.items():
            for face in dice[index]:
                next_counts[total + face] = next_counts.get(total + face, 0) + ways
        counts = next_counts
    return counts


def solution(dice):
    n = len(dice)
    best_wins = -1
    best_group = None

    for group in combinations(range(n), n // 2):
        others = [index for index in range(n) if index not in group]
        a_counts = sum_counts(dice, group)
        b_counts = sum_counts(dice, others)

        b_totals = sorted(b_counts)
        b_prefix = [0]
        for total in b_totals:
            b_prefix.append(b_prefix[-1] + b_counts[total])

        wins = 0
        for total, ways in a_counts.items():
            smaller = b_prefix[bisect_left(b_totals, total)]
            wins += ways * smaller

        if wins > best_wins:
            best_wins = wins
            best_group = group

    return [index + 1 for index in best_group]
