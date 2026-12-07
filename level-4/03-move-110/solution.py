def move_110(text):
    stack = []
    count = 0
    for char in text:
        stack.append(char)
        if len(stack) >= 3 and stack[-3] == "1" and stack[-2] == "1" and stack[-1] == "0":
            del stack[-3:]
            count += 1

    rest = "".join(stack)
    last_zero = rest.rfind("0")
    return rest[:last_zero + 1] + "110" * count + rest[last_zero + 1:]


def solution(s):
    answer = []
    for text in s:
        answer.append(move_110(text))
    return answer
