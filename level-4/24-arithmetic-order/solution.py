def solution(arr):
    numbers = [int(arr[index]) for index in range(0, len(arr), 2)]
    operators = [arr[index] for index in range(1, len(arr), 2)]
    n = len(numbers)

    biggest = [[0] * n for _ in range(n)]
    smallest = [[0] * n for _ in range(n)]
    for index in range(n):
        biggest[index][index] = numbers[index]
        smallest[index][index] = numbers[index]

    for length in range(2, n + 1):
        for left in range(n - length + 1):
            right = left + length - 1
            high = float("-inf")
            low = float("inf")
            for split in range(left, right):
                if operators[split] == "+":
                    high = max(high, biggest[left][split] + biggest[split + 1][right])
                    low = min(low, smallest[left][split] + smallest[split + 1][right])
                else:
                    high = max(high, biggest[left][split] - smallest[split + 1][right])
                    low = min(low, smallest[left][split] - biggest[split + 1][right])
            biggest[left][right] = high
            smallest[left][right] = low

    return biggest[0][n - 1]
