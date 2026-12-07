def solution(strs, t):
    pieces = set(strs)
    lengths = sorted(set(len(piece) for piece in strs))
    impossible = float("inf")
    best = [impossible] * (len(t) + 1)
    best[0] = 0

    for end in range(1, len(t) + 1):
        for length in lengths:
            start = end - length
            if start < 0:
                break
            if best[start] + 1 < best[end] and t[start:end] in pieces:
                best[end] = best[start] + 1

    if best[len(t)] == impossible:
        return -1
    return best[len(t)]
