# 🧩 지형 이동

- Programmers ID: 62050
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/62050
- Level: 4
- Source: Summer/Winter Coding(2019)
- Stage: Level 4 Core 14
- Prerequisites: heapq, 격자 탐색, Level 3 10 섬 연결하기의 최소 신장 트리
- Core concepts: 격자에서 프림 알고리즘, 공짜 이동은 비용 0

## 🎯 이 문제에서 배우는 것

모든 칸을 가장 싸게 연결하는 문제를 최소 신장 트리로 보고 힙을 쓰는 프림 알고리즘으로 풉니다.

## 🔎 문제 핵심

N × N 격자 land의 각 칸에 높이가 있습니다. 상하좌우 이웃으로 움직일 때 높이 차이가 height 이하면 그냥 가고 더 크면 높이 차이만큼의 비용으로 사다리를 놓습니다. 한 번 놓은 사다리는 계속 씁니다. 모든 칸을 방문하는 데 드는 사다리 비용의 최솟값을 구합니다.

## 💭 먼저 생각해 보기

칸을 점, 이웃한 두 칸을 선으로 보고 선의 비용을 "사다리가 필요 없으면 0, 필요하면 높이 차이"로 정하면, 모든 점을 연결하는 가장 싼 선들의 모음을 찾는 문제가 됩니다. Level 3 10번에서는 선을 정렬해 크루스칼로 풀었습니다. 지금 연결된 무리에서 가장 싼 선을 하나씩 더해 가는 방법도 있습니다.

## 🧪 예제 이해하기

height = 2입니다.

```text
 1  2  9  9
 1  2  9  9
 5  5  9  9
 5  5  9 20
```

왼쪽 위 1, 2 무리, 5 무리, 9 무리, 20 칸으로 나뉩니다. 1·2 무리와 5 무리 사이에서 가장 싼 사다리는 2와 5 사이의 3입니다. 9 무리는 5에서 가는 사다리 4가 2에서 가는 7보다 쌉니다. 20 칸은 9에서 가는 11뿐입니다. 3 + 4 + 11 = 18이 답입니다.

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

(0, 0)에서 시작해 힙에 (비용, 칸)을 넣습니다. 힙에서 가장 싼 칸을 꺼내 아직 방문하지 않았다면 방문하고 비용을 더합니다. 그 칸의 이웃을 "사다리 비용 또는 0"으로 힙에 넣습니다. 모든 칸을 방문하면 끝입니다. 비용 0인 칸이 먼저 꺼내지므로 같은 무리는 사다리 없이 먼저 모두 연결됩니다.

### 🐍 Python 코드

```python
import heapq


def solution(land, height):
    n = len(land)
    visited = [[False] * n for _ in range(n)]
    heap = [(0, 0, 0)]
    total = 0
    visited_count = 0

    while visited_count < n * n:
        cost, row, col = heapq.heappop(heap)
        if visited[row][col]:
            continue
        visited[row][col] = True
        visited_count += 1
        total += cost

        for d_row, d_col in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            next_row = row + d_row
            next_col = col + d_col
            if 0 <= next_row < n and 0 <= next_col < n and not visited[next_row][next_col]:
                gap = abs(land[row][col] - land[next_row][next_col])
                ladder = gap if gap > height else 0
                heapq.heappush(heap, (ladder, next_row, next_col))

    return total
```

### 📖 코드 해설

heapq는 리스트를 최소 힙으로 다룹니다. 튜플은 첫 값부터 비교하므로 비용이 가장 작은 칸이 먼저 나옵니다.

같은 칸이 서로 다른 비용으로 여러 번 힙에 들어갈 수 있습니다. 처음 꺼낸 것이 가장 싼 연결이므로, 이미 방문한 칸은 continue로 건너뜁니다. 이렇게 하면 이미 연결된 칸끼리의 선은 버려지고 새 칸을 잇는 가장 싼 선만 쓰입니다. 이것이 프림 알고리즘입니다.

### ⏱️ 시간 복잡도

칸 수를 V = N²이라 합니다. 칸마다 이웃 4개를 힙에 넣으므로 힙에 들어가는 항목이 O(V)이고 넣고 빼는 데 O(log V)씩 들어 전체 O(V log V)입니다.

### 💾 공간 복잡도

방문 표와 힙이 O(V)입니다.

## ⚠️ 실수하기 쉬운 점

- BFS로 무리를 먼저 나누고 크루스칼을 써도 맞지만 코드가 길어집니다. 비용 0인 선을 같이 넣는 프림은 무리 나누기를 따로 하지 않아도 됩니다.
- 다익스트라처럼 시작점부터의 누적 거리를 넣으면 안 됩니다. 힙에는 그 선 하나의 비용만 넣습니다.

## ✅ 배운 것

모든 곳을 가장 싸게 잇는 문제는 최소 신장 트리이고 격자처럼 이웃이 정해진 그래프에서는 힙으로 가장 싼 선을 고르는 프림이 간단합니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] 프림과 다익스트라에서 힙에 넣는 값이 어떻게 다른지 설명하기

## 🚀 이어 풀어 볼 문제

- [섬 연결하기](https://school.programmers.co.kr/learn/courses/30/lessons/42861) (`42861`) — 같은 최소 신장 트리를 크루스칼로 풉니다.
- [합승 택시 요금](https://school.programmers.co.kr/learn/courses/30/lessons/72413) (`72413`) — 힙을 쓰는 다익스트라와 비교합니다.
