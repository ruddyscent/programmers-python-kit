def solution(distance, rocks, n):
    points = sorted(rocks)
    points.append(distance)

    def removed_count(min_gap):
        removed = 0
        previous = 0
        for point in points:
            if point - previous < min_gap:
                removed += 1
            else:
                previous = point
        return removed

    low = 1
    high = distance
    while low < high:
        middle = (low + high + 1) // 2
        if removed_count(middle) <= n:
            low = middle
        else:
            high = middle - 1
    return low
