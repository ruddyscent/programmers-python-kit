import heapq


def solution(n, start, end, roads, traps):
    trap_bit = [0] * (n + 1)
    for index, trap in enumerate(traps):
        trap_bit[trap] = 1 << index

    graph = [[] for _ in range(n + 1)]
    for p, q, time in roads:
        graph[p].append((q, time, False))
        graph[q].append((p, time, True))

    inf = float("inf")
    distance = [[inf] * (1 << len(traps)) for _ in range(n + 1)]
    distance[start][0] = 0
    heap = [(0, start, 0)]

    while heap:
        total, room, mask = heapq.heappop(heap)
        if room == end:
            return total
        if total > distance[room][mask]:
            continue
        room_active = mask & trap_bit[room] != 0
        for next_room, time, reversed_road in graph[room]:
            next_active = mask & trap_bit[next_room] != 0
            flipped = room_active != next_active
            if flipped != reversed_road:
                continue
            next_mask = mask ^ trap_bit[next_room]
            next_total = total + time
            if next_total < distance[next_room][next_mask]:
                distance[next_room][next_mask] = next_total
                heapq.heappush(heap, (next_total, next_room, next_mask))
