# 🧩 외벽 점검

- Programmers ID: 60062
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/60062
- Level: 3
- Source: 2020 KAKAO BLIND RECRUITMENT
- Stage: Level 4 Core 18
- Prerequisites: permutations, Level 3 원형 배열 펼치기
- Core concepts: 원형을 두 배로 펼치기, 순열 완전탐색, 적은 인원부터 확인

## 🎯 이 문제에서 배우는 것

원 위의 문제를 직선 두 바퀴로 펼치고 입력이 작을 때 순열을 모두 시도하는 완전탐색을 설계합니다.

## 🔎 문제 핵심

둘레가 n미터인 원형 외벽에 취약 지점 weak가 있습니다. 친구들은 1시간 동안 dist[i]미터까지 벽을 따라 걸을 수 있고 아무 곳에서나 출발해 시계·반시계 어느 방향으로든 걷습니다. 모든 취약 지점을 점검하는 데 필요한 친구의 최소 인원을 구하고 모두 투입해도 안 되면 -1을 돌려줍니다.

## 💭 먼저 생각해 보기

취약 지점은 15개 이하, 친구는 8명 이하입니다. 8명을 세우는 순서는 8! = 40,320가지라 모두 시도해 볼 만합니다. 원은 어디서 시작하느냐에 따라 끝 처리가 복잡한데, 직선으로 펼치면 쉬워지지 않을까요? 친구가 출발하는 곳은 어디로 정하면 손해가 없을까요?

## 🧪 예제 이해하기

n = 10, weak = [0, 3, 7], dist = [2, 3]입니다.

```text
두 바퀴 펼침  0  3  7  10  13  17
7에서 시작    7 ~ 10을 3미터 친구가 점검 (7, 10)
              13을 2미터 친구가 점검 (13 ~ 15)
```

10은 0번 지점, 13은 3번 지점입니다. 두 명이면 되고 한 명으로는 안 되므로 답은 2입니다. dist가 [1]뿐이면 -1입니다.

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

1. weak 뒤에 각 지점 + n을 붙여 두 바퀴로 펼칩니다. 시작 지점 start부터 weak 길이만큼만 보면 원 한 바퀴입니다.
2. 친구는 시계 방향으로만 걷는다고 봐도 됩니다. 반시계로 걷는 친구는 반대쪽 끝에서 시계로 걸은 것과 같습니다.
3. 친구는 아직 점검하지 않은 첫 취약 지점에서 출발하는 것이 가장 좋습니다.
4. 인원 count를 1명부터 늘리고 거리가 긴 친구 count명을 세우는 모든 순서와 모든 시작 지점을 시도합니다.

### 🐍 Python 코드

```python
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
```

### 📖 코드 해설

reach는 지금 친구가 닿는 가장 먼 위치입니다. 다음 취약 지점이 reach보다 멀면 다음 친구를 그 지점에서 출발시킵니다. 친구를 다 썼는데 남은 지점이 있으면 이 순서는 실패입니다.

count명을 쓸 때 거리가 가장 긴 count명만 골라도 됩니다. 더 멀리 걷는 친구로 바꿔서 손해 보는 일은 없습니다. 그래서 friends를 내림차순으로 정렬하고 앞에서 count명을 자릅니다.

인원을 1명부터 늘리므로 처음 성공한 count가 곧 최소 인원입니다.

### ⏱️ 시간 복잡도

취약 지점 수를 W, 친구 수를 D라 합니다. 순열 수가 모든 count를 합쳐 O(D!)이고 순열마다 시작 지점 W개에서 지점 W개를 확인하므로 O(D! × W²)입니다. D = 8, W = 15이면 약 1,000만 번 안팎입니다.

### 💾 공간 복잡도

펼친 리스트가 O(W)이고 permutations는 순서를 하나씩 만들어 주므로 추가 공간은 O(D)입니다.

## ⚠️ 실수하기 쉬운 점

- 원을 펼치지 않고 % n으로 처리하면 마지막 지점에서 첫 지점으로 넘어가는 경우를 놓치기 쉽습니다.
- 친구의 출발 위치를 취약 지점 사이 아무 곳으로 잡으면 경우가 무한히 많아집니다. 첫 미점검 지점에서 출발하면 충분합니다.
- 큰 순서부터 확인하면 처음 성공이 최소가 아닙니다.

## ✅ 배운 것

입력이 작으면 순열 완전탐색이 가장 확실한 방법입니다. 원형 문제는 두 바퀴로 펼치면 직선 문제가 됩니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] 반시계로 걷는 친구를 시계 방향으로 바꿔 생각하는 이유 설명하기

## 🚀 이어 풀어 볼 문제

- [피로도](https://school.programmers.co.kr/learn/courses/30/lessons/87946) (`87946`) — 순서를 모두 시도하는 완전탐색을 복습합니다.
- [불량 사용자](https://school.programmers.co.kr/learn/courses/30/lessons/64064) (`64064`) — 고르는 경우를 모두 만들어 조건을 확인합니다.
