# 🧩 코딩 테스트 공부

- Programmers ID: 118668
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/118668
- Level: 3
- Source: 2022 KAKAO TECH INTERNSHIP
- Stage: Level 4 Core 26
- Prerequisites: 2차원 리스트, Level 3 23 등굣길의 격자 DP
- Core concepts: 2차원 상태 DP, 목표를 넘는 값은 목표로 자르기

## 🎯 이 문제에서 배우는 것

두 능력치 (알고력, 코딩력)를 칸 좌표로 보고 작은 칸에서 큰 칸으로 최소 시간을 퍼뜨리는 DP를 배웁니다.

## 🔎 문제 핵심

처음 알고력 alp, 코딩력 cop에서 시작합니다. 1시간 공부하면 둘 중 하나가 1 오릅니다. problems의 문제 [alp_req, cop_req, alp_rwd, cop_rwd, cost]는 능력치가 요구치 이상일 때 풀 수 있고 cost시간 걸려 능력치가 각각 alp_rwd, cop_rwd만큼 오릅니다. 같은 문제를 여러 번 풀어도 됩니다. 모든 문제를 풀 수 있는 능력치에 도달하는 최소 시간을 구합니다.

## 💭 먼저 생각해 보기

목표는 "모든 문제의 요구치 이상"이므로 알고력 목표는 alp_req의 최댓값, 코딩력 목표는 cop_req의 최댓값입니다. 목표를 넘는 능력치는 더 쓸모가 있을까요? 능력치는 줄지 않으니 작은 칸부터 차례로 계산하면 되지 않을까요?

## 🧪 예제 이해하기

alp = 0, cop = 0, problems = [[0, 0, 2, 2, 3], [4, 4, 0, 0, 1]]입니다. 목표는 (4, 4)입니다.

```text
공부만 하기               8시간
1번 문제 두 번            3 + 3 = 6시간   (0,0) -> (2,2) -> (4,4)
1번 한 번 + 공부 4시간    3 + 4 = 7시간
```

답은 6입니다.

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

time[a][c]는 능력치 (a, c)에 도달하는 최소 시간입니다. 칸을 a와 c가 작은 순서로 돌며 세 종류의 이동을 퍼뜨립니다.

- 알고리즘 공부: (a + 1, c)로 1시간
- 코딩 공부: (a, c + 1)로 1시간
- 풀 수 있는 문제: (a + 보상, c + 보상)으로 cost시간

목표보다 큰 능력치는 목표로 잘라서 같은 칸으로 봅니다. 시작 능력치가 이미 목표 이상이어도 목표로 자릅니다.

### 🐍 Python 코드

```python
def solution(alp, cop, problems):
    target_alp = max(problem[0] for problem in problems)
    target_cop = max(problem[1] for problem in problems)
    alp = min(alp, target_alp)
    cop = min(cop, target_cop)

    impossible = float("inf")
    time = [[impossible] * (target_cop + 1) for _ in range(target_alp + 1)]
    time[alp][cop] = 0

    for a in range(alp, target_alp + 1):
        for c in range(cop, target_cop + 1):
            now = time[a][c]
            if now == impossible:
                continue
            if a < target_alp and now + 1 < time[a + 1][c]:
                time[a + 1][c] = now + 1
            if c < target_cop and now + 1 < time[a][c + 1]:
                time[a][c + 1] = now + 1
            for alp_req, cop_req, alp_rwd, cop_rwd, cost in problems:
                if a >= alp_req and c >= cop_req:
                    next_a = min(a + alp_rwd, target_alp)
                    next_c = min(c + cop_rwd, target_cop)
                    if now + cost < time[next_a][next_c]:
                        time[next_a][next_c] = now + cost

    return time[target_alp][target_cop]
```

### 📖 코드 해설

모든 이동은 a와 c를 줄이지 않습니다. 그래서 (a, c)를 처리할 때 이미 이 칸으로 오는 모든 이동이 끝나 있습니다. 보상이 둘 다 0인 문제는 같은 칸으로 돌아오지만 시간만 늘어 갱신되지 않습니다.

for 문에서 `alp_req, cop_req, alp_rwd, cop_rwd, cost`처럼 다섯 이름을 한 번에 받는 것은 리스트 원소 다섯 개를 풀어 넣는 문법입니다.

```text
(0,0) 0 -> (2,2) 3 -> (4,4) 6
```

### ⏱️ 시간 복잡도

목표 능력치를 A, C, 문제 수를 P라 합니다. 칸이 O(A × C)개이고 칸마다 문제를 모두 보므로 O(A × C × P)입니다. 150 × 150 × 100 = 약 225만 번입니다.

### 💾 공간 복잡도

time 표가 O(A × C)입니다.

## ⚠️ 실수하기 쉬운 점

- 목표를 넘는 능력치를 자르지 않으면 표 밖으로 나가거나 표를 불필요하게 크게 만들어야 합니다.
- 시작 능력치가 이미 목표 이상인 경우도 잘라야 time[alp][cop]이 표 안에 있습니다.
- 모든 문제를 풀어야 하는 것이 아니라 풀 수 있는 능력치에 도달하면 됩니다.

## ✅ 배운 것

값이 줄지 않는 두 수를 상태로 쓰면 격자 DP처럼 작은 칸부터 채울 수 있고 목표를 넘는 값은 목표로 묶습니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] 처음부터 목표를 넘는 입력으로 0이 나오는지 확인하기

## 🚀 이어 풀어 볼 문제

- [등굣길](https://school.programmers.co.kr/learn/courses/30/lessons/42898) (`42898`) — 격자 칸을 차례로 채우는 DP를 복습합니다.
- [에어컨](https://school.programmers.co.kr/learn/courses/30/lessons/214289) (`214289`) — 시간과 온도를 상태로 쓰는 다른 2차원 DP입니다.
