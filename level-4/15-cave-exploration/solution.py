from collections import deque


def solution(n, path, order):
    graph = [[] for _ in range(n)]
    for a, b in path:
        graph[a].append(b)
        graph[b].append(a)

    before = [-1] * n
    after = [-1] * n
    for first, second in order:
        before[second] = first
        after[first] = second

    if before[0] != -1:
        return False

    visited = [False] * n
    waiting = [False] * n
    queue = deque()
    visited_count = 0

    def visit(room):
        nonlocal visited_count
        visited[room] = True
        visited_count += 1
        queue.append(room)
        released = after[room]
        if released != -1 and waiting[released]:
            waiting[released] = False
            visited[released] = True
            visited_count += 1
            queue.append(released)

    visit(0)
    while queue:
        room = queue.popleft()
        for next_room in graph[room]:
            if visited[next_room] or waiting[next_room]:
                continue
            if before[next_room] != -1 and not visited[before[next_room]]:
                waiting[next_room] = True
            else:
                visit(next_room)

    return visited_count == n
