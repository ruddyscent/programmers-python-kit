# 🧩 양과 늑대

- Programmers ID: 92343
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/92343
- Level: 3
- Source: 2022 KAKAO BLIND RECRUITMENT
- Stage: Level 4 Core 19
- Prerequisites: 재귀, 집합, 비트 연산
- Core concepts: 방문한 노드 집합을 상태로 보기, 비트마스크, 같은 상태 건너뛰기

## 🎯 이 문제에서 배우는 것

지나온 길이 아니라 "지금까지 모은 노드의 집합"을 상태로 보고 그 집합을 비트마스크 정수 하나로 나타내 탐색합니다.

## 🔎 문제 핵심

이진 나무의 각 노드에 양(0) 또는 늑대(1)가 있습니다. 루트 0번에는 양이 있고 거기서 출발합니다. 노드를 방문하면 그 동물이 따라옵니다. 늑대 수가 양 수 이상이 되면 양을 모두 잃으므로 그런 이동은 할 수 없습니다. 모을 수 있는 양의 최대 수를 구합니다.

## 💭 먼저 생각해 보기

이미 방문한 노드는 언제든 다시 지나갈 수 있습니다. 그러니 다음에 갈 수 있는 노드는 "방문한 노드의 자식 중 아직 방문하지 않은 노드" 전체입니다. 같은 노드들을 다른 순서로 모았다면 그 뒤의 상황도 같지 않을까요?

## 🧪 예제 이해하기

info = [0, 1, 0, 0], edges = [[0, 1], [1, 2], [0, 3]]입니다.

```text
      0(양)
     /     \
   1(늑대)  3(양)
   |
   2(양)
```

0에서 바로 1로 가면 양 1, 늑대 1이라 갈 수 없습니다. 먼저 3을 모으면 양 2, 늑대 0이고 그다음 1로 가면 양 2, 늑대 1이라 괜찮습니다. 마지막으로 2를 모으면 양 3입니다. 답은 3입니다.

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

방문한 노드 집합을 정수 visited로 나타냅니다. i번 노드를 방문했으면 i번째 비트가 1입니다. edges를 훑어 부모는 방문했고 자식은 아직인 간선을 찾아, 그 자식으로 갔을 때 늑대가 양보다 적으면 다음 상태로 갑니다. 이미 본 visited는 다시 보지 않습니다.

### 🐍 Python 코드

```python
def solution(info, edges):
    seen = set()
    best = 0

    def explore(visited, sheep, wolves):
        nonlocal best
        if visited in seen:
            return
        seen.add(visited)
        best = max(best, sheep)

        for parent, child in edges:
            if visited & (1 << parent) and not visited & (1 << child):
                next_sheep = sheep
                next_wolves = wolves
                if info[child] == 0:
                    next_sheep += 1
                else:
                    next_wolves += 1
                if next_wolves < next_sheep:
                    explore(visited | (1 << child), next_sheep, next_wolves)

    explore(1, 1, 0)
    return best
```

### 📖 코드 해설

처음 visited = 1은 0번 비트만 1, 곧 루트만 방문한 상태입니다. `visited & (1 << parent)`가 0이 아니면 parent를 방문했다는 뜻이고 `visited | (1 << child)`는 child를 방문 목록에 더한 새 정수입니다.

양과 늑대 수는 visited만 알면 정해집니다. 그래서 같은 visited에 두 번째로 도착하면 그 뒤의 탐색 결과도 같으므로 바로 돌아갑니다. seen이 없으면 같은 집합을 여러 순서로 계속 다시 탐색해, 노드 17개짜리 나무에서도 매우 오래 걸릴 수 있습니다.

```text
visited = 0b1001   0번, 3번 방문
갈 수 있는 자식    1번 (부모 0 방문)
```

### ⏱️ 시간 복잡도

노드 수를 N이라 합니다. visited는 최대 2^N가지이고 상태마다 간선 N - 1개를 보므로 O(2^N × N)입니다. N = 17이면 약 200만 번입니다. 실제로는 늑대 조건 때문에 갈 수 있는 상태가 훨씬 적습니다.

### 💾 공간 복잡도

seen 집합이 최대 O(2^N), 재귀 깊이가 O(N)입니다.

## ⚠️ 실수하기 쉬운 점

- 루트에서 한 줄로 내려가는 DFS만 하면 다른 가지를 먼저 모으고 돌아오는 경우를 놓칩니다.
- 늑대 수가 양 수와 같아져도 실패입니다.
- 지나온 순서까지 상태로 보면 같은 상황을 여러 번 탐색합니다.

## ✅ 배운 것

결과가 "무엇을 모았는가"에만 달려 있으면 그 집합이 상태이고 작은 집합은 비트마스크 정수 하나로 나타낼 수 있습니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] 비트 연산 &, |, <<를 작은 수로 손 계산하기

## 🚀 이어 풀어 볼 문제

- [피로도](https://school.programmers.co.kr/learn/courses/30/lessons/87946) (`87946`) — 조건을 지키며 방문 순서를 모두 시도합니다.
- [여행경로](https://school.programmers.co.kr/learn/courses/30/lessons/43164) (`43164`) — 백트래킹으로 경로를 고르는 문제를 복습합니다.
