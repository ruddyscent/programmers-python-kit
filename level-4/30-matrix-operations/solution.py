from collections import deque


def solution(rc, operations):
    left = deque(row[0] for row in rc)
    right = deque(row[-1] for row in rc)
    middle = deque(deque(row[1:-1]) for row in rc)

    for operation in operations:
        if operation == "ShiftRow":
            left.appendleft(left.pop())
            right.appendleft(right.pop())
            middle.appendleft(middle.pop())
        else:
            middle[0].appendleft(left.popleft())
            right.appendleft(middle[0].pop())
            middle[-1].append(right.pop())
            left.append(middle[-1].popleft())

    answer = []
    for first, inner, last in zip(left, middle, right):
        answer.append([first] + list(inner) + [last])
    return answer
