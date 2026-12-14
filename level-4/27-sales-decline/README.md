# 🧩 매출 하락 최소화

- Programmers ID: 72416
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/72416
- Level: 4
- Source: 2021 KAKAO BLIND RECRUITMENT
- Stage: Level 4 Core 27
- Prerequisites: 나무 모양 그래프, 22 도둑질의 고르거나 건너뛰기 DP
- Core concepts: 트리 DP, 자식부터 계산하기, "적어도 하나" 조건 처리

## 🎯 이 문제에서 배우는 것

나무의 아래쪽(자식)부터 결과를 모아 위로 올리는 트리 DP를 배웁니다. "팀에서 적어도 한 명"이라는 조건을 추가 비용 하나로 처리합니다.

## 🔎 문제 핵심

직원 1번은 CEO입니다. links의 [a, b]는 a가 팀장인 팀에 b가 팀원으로 있다는 뜻입니다. 팀장은 자기 팀의 팀장이면서 위 팀의 팀원일 수 있습니다. 모든 팀에서 적어도 한 명이 워크숍에 가야 합니다. sales[i]는 i + 1번 직원의 하루 매출입니다. 참석자 매출 합의 최솟값을 구합니다. 직원은 최대 30만 명입니다.

## 💭 먼저 생각해 보기

한 팀은 팀장과 그 바로 아래 팀원들입니다. 팀장이 가면 그 팀은 해결되고 팀장이 안 가면 팀원 중 누군가는 가야 합니다. 팀원이 자기 팀의 팀장이기도 하다면, 그 사람이 가는지에 따라 아래 팀의 비용도 달라집니다. 사람마다 "간다"와 "안 간다" 두 경우의 최소 비용을 알면 어떨까요?

## 🧪 예제 이해하기

sales = [2, 6, 4, 1], links = [[1, 2], [2, 3], [2, 4]]입니다.

```text
     1(2)
      |
     2(6)
    /    \
  3(4)   4(1)
```

팀은 {1, 2}와 {2, 3, 4}입니다. 2번 혼자 가면 두 팀이 모두 해결되지만 6입니다. 1번과 4번이 가면 2 + 1 = 3입니다. 답은 3입니다.

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

직원 v마다 두 값을 구합니다. 이때 v가 팀장인 팀(아래 팀)은 반드시 해결된 상태여야 합니다. v가 속한 위 팀은 부모가 처리합니다.

- present[v]: v가 간다. sales[v] + 자식마다 min(absent, present)
- absent[v]: v가 안 간다. 자식마다 min(absent, present)를 더하되, 자식이 아무도 가지 않았다면 가장 싸게 한 명을 보내는 추가 비용을 더합니다.

추가 비용은 자식마다 max(0, present - absent) 중 가장 작은 값입니다. 이미 가는 자식이 있으면 0입니다. 자식이 없는 직원은 absent = 0, present = 자기 매출입니다.

### 🐍 Python 코드

```python
def solution(sales, links):
    n = len(sales)
    children = [[] for _ in range(n + 1)]
    for leader, member in links:
        children[leader].append(member)

    order = [1]
    for employee in order:
        order.extend(children[employee])

    absent = [0] * (n + 1)
    present = [0] * (n + 1)
    for employee in reversed(order):
        present[employee] = sales[employee - 1]
        if not children[employee]:
            continue

        base = 0
        extra = float("inf")
        for child in children[employee]:
            base += min(absent[child], present[child])
            extra = min(extra, max(0, present[child] - absent[child]))
        present[employee] += base
        absent[employee] = base + extra

    return min(absent[1], present[1])
```

### 📖 코드 해설

order는 1번부터 BFS 순서로 직원을 모은 리스트입니다. `for employee in order:` 안에서 order에 자식을 붙이면 반복이 붙인 원소까지 이어집니다. 이렇게 하면 deque 없이 위에서 아래 순서를 얻습니다. reversed(order)로 거꾸로 돌면 자식이 부모보다 먼저 계산됩니다. 직원이 30만 명이고 나무가 한 줄로 길 수 있어 재귀 대신 이 방법을 썼습니다.

```text
직원     4    3    2    1
absent   0    0    1    6
present  1    4    6    3
```

2번에서 base = min(0,4) + min(0,1) = 0이고 extra = min(4, 1) = 1이라 absent[2] = 1, present[2] = 6 + 0 = 6입니다. 1번은 present[1] = 2 + min(absent[2], present[2]) = 2 + 1 = 3, absent[1] = 1 + max(0, 6 - 1) = 6이라 답은 3입니다.

### ⏱️ 시간 복잡도

직원 수를 N이라 합니다. 직원마다 자식을 한 번씩 보므로 O(N)입니다.

### 💾 공간 복잡도

자식 목록, 순서 리스트, 두 DP 리스트가 O(N)입니다.

## ⚠️ 실수하기 쉬운 점

- 팀장이 안 갈 때 팀원 중 아무도 안 가는 경우를 막지 않으면 조건을 어깁니다.
- 직원 번호는 1부터, sales의 인덱스는 0부터라 sales[employee - 1]입니다.
- 재귀 DFS는 나무가 한 줄일 때 재귀 한도를 넘습니다.

## ✅ 배운 것

트리 DP는 자식들의 결과를 모아 부모의 결과를 만듭니다. "적어도 하나"는 가장 싼 하나를 강제로 바꾸는 추가 비용으로 처리합니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] 예제의 absent와 present 표를 손으로 채워 보기

## 🚀 이어 풀어 볼 문제

- [다단계 칫솔 판매](https://school.programmers.co.kr/learn/courses/30/lessons/77486) (`77486`) — 나무에서 값을 부모 쪽으로 올려 보냅니다.
- [전력망을 둘로 나누기](https://school.programmers.co.kr/learn/courses/30/lessons/86971) (`86971`) — 나무를 나눈 뒤 각 부분의 크기를 셉니다.
