def solution(cookie):
    n = len(cookie)
    best = 0

    for middle in range(n - 1):
        left = middle
        right = middle + 1
        left_sum = cookie[left]
        right_sum = cookie[right]

        while True:
            if left_sum == right_sum:
                best = max(best, left_sum)
            if left_sum <= right_sum and left > 0:
                left -= 1
                left_sum += cookie[left]
            elif left_sum > right_sum and right < n - 1:
                right += 1
                right_sum += cookie[right]
            else:
                break

    return best
