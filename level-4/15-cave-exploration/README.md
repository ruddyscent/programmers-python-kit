# 🧩 동굴 탐험

- Programmers ID: 67260
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/67260
- Level: 4
- Source: 2020 카카오 인턴십
- Stage: Level 4 Core 15
- Prerequisites: Level 3 BFS, 인접 리스트, deque
- Core concepts: 선행 조건이 있는 탐색, 대기 목록에 미뤄 두기

## 🎯 이 문제에서 배우는 것

"A를 먼저 방문해야 B에 들어갈 수 있다"는 조건이 있는 그래프 탐색에서, 아직 못 가는 곳을 대기시켰다가 조건이 풀릴 때 다시 넣는 방법을 배웁니다.

## 🔎 문제 핵심

방이 0번부터 n - 1번까지 있고 path는 방을 잇는 통로입니다. 통로는 나무 모양이라 두 방 사이의 길이 하나뿐입니다. 0번 방에서 출발해 모든 방을 방문해야 합니다. order의 [A, B]는 A를 B보다 먼저 방문해야 한다는 뜻입니다. 이미 방문한 방은 다시 지나갈 수 있습니다. 모든 방을 방문할 수 있으면 True, 아니면 False를 돌려줍니다.

## 💭 먼저 생각해 보기

방은 다시 지나갈 수 있으므로, 한 번 들어갈 수 있게 된 방은 나중에 언제든 들어갈 수 있습니다. 그렇다면 "지금 들어갈 수 있는 방은 모두 들어간다"고 해도 손해가 없습니다. 아직 들어갈 수 없는 방은 어디에 두었다가 언제 다시 볼까요?

## 🧪 예제 이해하기

n = 4, path = [[0, 1], [1, 2], [0, 3]]입니다.

```text
2 - 1 - 0 - 3
```

order = [[3, 2]]이면 0에서 1, 3을 방문하고 2는 3을 먼저 방문했으므로 바로 들어갑니다. True입니다.

order = [[2, 1]]이면 1에 가려면 2를 먼저 방문해야 하는데, 2에 가려면 1을 지나야 합니다. 1과 2를 끝내 방문하지 못하므로 False입니다.

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

before[B] = A, after[A] = B로 조건을 저장합니다. 0번에서 BFS를 하다가 이웃 방의 before가 아직 방문 전이면, 그 방을 waiting에 표시하고 넘어갑니다. 어떤 방을 방문할 때 after에 적힌 방이 기다리고 있으면 그 방도 바로 방문합니다. BFS가 끝났을 때 방문한 방 수가 n이면 성공입니다.

0번 방에 선행 조건이 있으면 처음부터 들어갈 수 없으므로 False입니다.

### 🐍 Python 코드

```python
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
```

### 📖 코드 해설

문제 조건에서 한 방은 먼저 가야 할 방이 많아야 하나이고 먼저 가야 할 방이면서 동시에 나중에 갈 방일 수는 없습니다. 그래서 before와 after를 리스트 하나씩으로 표현하고 대기에서 풀려난 방이 또 다른 방을 풀어 주는 일도 없습니다.

waiting에 표시된 방은 이웃 방을 통해서만 도착할 수 있었으므로, 풀려날 때 바로 방문해도 됩니다. 나무 모양이라 그 방으로 가는 길이 이미 열려 있기 때문입니다.

nonlocal은 안쪽 함수 visit에서 바깥 함수의 visited_count를 바꾸겠다는 표시입니다.

### ⏱️ 시간 복잡도

방 수를 n이라 합니다. 방마다 한 번 방문하고 통로마다 양쪽에서 한 번씩 보므로 O(n)입니다.

### 💾 공간 복잡도

인접 리스트와 표시 리스트, 큐가 O(n)입니다.

## ⚠️ 실수하기 쉬운 점

- 0번 방에 선행 조건이 붙는 경우를 따로 확인해야 합니다.
- 대기 방을 풀어 줄 때 큐에 넣지 않으면 그 방 너머의 방들을 탐색하지 못합니다.
- 재귀 DFS는 방이 20만 개라 재귀 한도를 넘을 수 있습니다.

## ✅ 배운 것

조건이 풀릴 때까지 미뤄 두는 대기 목록을 두면, 순서 조건이 있는 탐색도 BFS 한 번으로 끝납니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] 두 방이 서로를 기다려 실패하는 예를 직접 만들어 보기

## 🚀 이어 풀어 볼 문제

- [가장 먼 노드](https://school.programmers.co.kr/learn/courses/30/lessons/49189) (`49189`) — 인접 리스트와 BFS를 복습합니다.
- [트리 트리오 중간값](https://school.programmers.co.kr/learn/courses/30/lessons/68937) (`68937`) — 나무 모양 그래프를 탐색하는 다른 문제입니다.
