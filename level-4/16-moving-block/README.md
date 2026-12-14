# 🧩 블록 이동하기

- Programmers ID: 60063
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/60063
- Level: 3
- Source: 2020 KAKAO BLIND RECRUITMENT
- Stage: Level 4 Core 16
- Prerequisites: Level 3 BFS, 튜플, frozenset
- Core concepts: 여러 칸을 차지하는 상태의 BFS, 벽으로 둘러싸기

## 🎯 이 문제에서 배우는 것

로봇이 두 칸을 차지할 때 "두 칸의 위치" 자체를 상태로 보고 BFS를 합니다. 지도 바깥에 벽을 둘러 경계 검사를 줄이는 방법도 씁니다.

## 🔎 문제 핵심

N × N 지도에서 0은 빈칸, 1은 벽입니다. 로봇은 가로로 이어진 두 칸 (1, 1), (1, 2)에서 시작합니다. 1초에 상하좌우로 한 칸 움직이거나, 두 칸 중 하나를 축으로 90도 회전합니다. 회전할 때는 돌아가는 쪽 대각선 칸이 비어 있어야 합니다. 로봇의 한 칸이 (N, N)에 닿는 가장 짧은 시간을 구합니다.

## 💭 먼저 생각해 보기

로봇 위치를 칸 하나로 나타낼 수 없습니다. 두 칸을 함께 기록하면 어떨까요? 그때 ((1, 1), (1, 2))와 ((1, 2), (1, 1))은 같은 상태인데 어떻게 하나로 볼까요?

## 🧪 예제 이해하기

5 × 5 지도가 모두 빈칸이라고 합시다.

```text
시작  (1,1)(1,2)
오른쪽 3번 -> (1,4)(1,5)
아래 4번   -> (5,4)(5,5)  도착
```

3 + 4 = 7초입니다. 회전으로 세로가 되어 내려가도 7초보다 빠르지 않으므로 답은 7입니다.

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

지도 둘레에 벽 1을 한 줄씩 덧대면 좌표가 1부터 N까지가 되어 문제 좌표와 같아지고 경계 밖을 따로 검사하지 않아도 됩니다.

한 상태에서 갈 수 있는 상태는 다음과 같습니다.

- 이동: 두 칸을 같은 방향으로 한 칸 옮깁니다. 두 칸 모두 비어야 합니다.
- 회전: 가로 상태에서 위(또는 아래) 두 칸이 모두 비어 있으면 왼쪽 칸 축, 오른쪽 칸 축 회전이 각각 가능합니다. 세로 상태도 같은 방식으로 왼쪽·오른쪽 두 칸을 봅니다.

방문 확인에는 두 칸을 frozenset으로 묶어 순서를 없앤 값을 씁니다.

### 🐍 Python 코드

```python
from collections import deque


def solution(board):
    n = len(board)
    padded = [[1] * (n + 2)]
    for row in board:
        padded.append([1] + row + [1])
    padded.append([1] * (n + 2))

    def next_positions(first, second):
        (r1, c1), (r2, c2) = first, second
        result = []
        for d_row, d_col in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            new_first = (r1 + d_row, c1 + d_col)
            new_second = (r2 + d_row, c2 + d_col)
            if padded[new_first[0]][new_first[1]] == 0 and padded[new_second[0]][new_second[1]] == 0:
                result.append((new_first, new_second))

        if r1 == r2:
            for d_row in (1, -1):
                if padded[r1 + d_row][c1] == 0 and padded[r2 + d_row][c2] == 0:
                    result.append(((r1, c1), (r1 + d_row, c1)))
                    result.append(((r2, c2), (r2 + d_row, c2)))
        else:
            for d_col in (1, -1):
                if padded[r1][c1 + d_col] == 0 and padded[r2][c2 + d_col] == 0:
                    result.append(((r1, c1), (r1, c1 + d_col)))
                    result.append(((r2, c2), (r2, c2 + d_col)))
        return result

    start = ((1, 1), (1, 2))
    seen = {frozenset(start)}
    queue = deque([(start[0], start[1], 0)])
    while queue:
        first, second, time = queue.popleft()
        if first == (n, n) or second == (n, n):
            return time
        for new_first, new_second in next_positions(first, second):
            key = frozenset((new_first, new_second))
            if key not in seen:
                seen.add(key)
                queue.append((new_first, new_second, time + 1))
```

### 📖 코드 해설

`[1] + row + [1]`은 각 줄 앞뒤에 벽을 붙인 새 리스트입니다. 입력 board는 바꾸지 않습니다.

frozenset은 바꿀 수 없는 집합이라 집합의 원소(seen)로 쓸 수 있습니다. 순서가 없으므로 두 칸을 어떤 순서로 적어도 같은 값입니다.

회전 조건을 보면 가로 상태 (r, c), (r, c + 1)에서 위쪽 두 칸 (r - 1, c), (r - 1, c + 1)이 모두 비어야 합니다. 그 두 칸이 비면 왼쪽 칸을 축으로 돌아 (r, c), (r - 1, c)가 되거나, 오른쪽 칸을 축으로 돌아 (r, c + 1), (r - 1, c + 1)이 됩니다. 축이 아닌 칸은 대각선 칸을 지나 새 칸으로 가므로, 두 칸이 모두 비어야 한다는 조건 하나로 두 회전을 함께 확인합니다.

```text
가로에서 위로 회전          . .      a .      . b
                            a b  ->  a .  또는 . b
```

### ⏱️ 시간 복잡도

지도 크기를 N이라 합니다. 상태는 칸 수 × 방향 2가지로 O(N²)이고 상태마다 다음 상태가 최대 8개라 BFS 전체가 O(N²)입니다.

### 💾 공간 복잡도

덧댄 지도, 방문 집합, 큐가 O(N²)입니다.

## ⚠️ 실수하기 쉬운 점

- 회전할 때 대각선 칸 검사를 빠뜨리면 벽을 뚫고 돕니다.
- 두 칸의 순서를 바꾼 같은 상태를 다른 상태로 세면 같은 곳을 여러 번 탐색합니다.
- 두 칸 중 하나만 (N, N)에 닿아도 도착입니다.

## ✅ 배운 것

여러 칸을 차지하는 물체도 그 위치 전체를 하나의 상태로 보면 보통의 BFS로 최단 시간을 구합니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] 회전이 막히는 벽 배치를 손으로 그려 보기

## 🚀 이어 풀어 볼 문제

- [게임 맵 최단거리](https://school.programmers.co.kr/learn/courses/30/lessons/1844) (`1844`) — 칸 하나를 상태로 쓰는 격자 BFS를 복습합니다.
- [단어 변환](https://school.programmers.co.kr/learn/courses/30/lessons/43163) (`43163`) — 칸이 아닌 것을 상태로 보는 BFS입니다.
