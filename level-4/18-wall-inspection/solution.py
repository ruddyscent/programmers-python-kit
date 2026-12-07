from itertools import permutations


def solution(n, weak, dist):
    weak_count = len(weak)
    extended = weak + [point + n for point in weak]
    friends = sorted(dist, reverse=True)

    for count in range(1, len(friends) + 1):
        for order in permutations(friends[:count]):
            for start in range(weak_count):
                friend_index = 0
                reach = extended[start] + order[0]
                covered = True
                for index in range(start, start + weak_count):
                    if extended[index] > reach:
                        friend_index += 1
                        if friend_index == count:
                            covered = False
                            break
                        reach = extended[index] + order[friend_index]
                if covered:
                    return count
    return -1
