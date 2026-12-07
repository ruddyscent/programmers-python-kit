from bisect import bisect_left, bisect_right


def count_in_range(sorted_words, pattern):
    low = pattern.replace("?", "a")
    high = pattern.replace("?", "z")
    return bisect_right(sorted_words, high) - bisect_left(sorted_words, low)


def solution(words, queries):
    forward = {}
    backward = {}
    for word in words:
        forward.setdefault(len(word), []).append(word)
        backward.setdefault(len(word), []).append(word[::-1])
    for length in forward:
        forward[length].sort()
        backward[length].sort()

    answer = []
    for query in queries:
        length = len(query)
        if length not in forward:
            answer.append(0)
        elif query[0] != "?":
            answer.append(count_in_range(forward[length], query))
        else:
            answer.append(count_in_range(backward[length], query[::-1]))
    return answer
