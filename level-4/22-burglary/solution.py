def best_in_line(money, start, end):
    skip_last = 0
    take_last = 0
    for index in range(start, end):
        new_take = skip_last + money[index]
        new_skip = max(skip_last, take_last)
        take_last = new_take
        skip_last = new_skip
    return max(skip_last, take_last)


def solution(money):
    n = len(money)
    without_last = best_in_line(money, 0, n - 1)
    without_first = best_in_line(money, 1, n)
    return max(without_last, without_first)
