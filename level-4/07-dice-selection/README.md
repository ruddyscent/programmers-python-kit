# 🧩 주사위 고르기

- Programmers ID: 258709
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/258709
- Level: 3
- Source: 2024 KAKAO WINTER INTERNSHIP
- Stage: Level 4 Core 07
- Prerequisites: combinations, 딕셔너리로 개수 세기, Level 3 이분 탐색
- Core concepts: 합의 분포 만들기, bisect로 작은 값 개수 세기

## 🎯 이 문제에서 배우는 것

모든 경우를 하나하나 맞대지 않고 합별 개수를 모은 뒤 정렬과 이분 탐색으로 한꺼번에 비교합니다.

## 🔎 문제 핵심

주사위가 n개(짝수) 있고 dice[i]는 i + 1번 주사위의 여섯 면입니다. A가 n/2개를 가져가고 B가 나머지를 가집니다. 각자 주사위를 모두 굴려 합이 큰 쪽이 이깁니다. A가 이길 확률이 가장 높아지는 주사위 번호들을 오름차순 리스트로 돌려줍니다. 가장 좋은 선택은 하나뿐입니다.

## 💭 먼저 생각해 보기

주사위가 10개면 A는 5개를 고릅니다. 고르는 방법은 252가지입니다. A의 주사위 5개를 굴리는 경우는 6⁵ = 7,776가지이고 B도 같습니다. A의 경우와 B의 경우를 모두 짝지으면 고르는 방법마다 약 6천만 번 비교해야 합니다. 합이 같은 경우를 묶으면 어떻게 줄일 수 있을까요?

## 🧪 예제 이해하기

dice = [[1, 1, 1, 1, 6, 6], [2, 2, 2, 2, 2, 2]]입니다. 한 사람이 주사위 하나씩 가지므로 굴리는 경우는 6 × 6 = 36가지입니다.

```text
A가 1번을 고르면  A 합 {1: 4, 6: 2}, B 합 {2: 6}
                  A가 6일 때만 이김 -> 2 × 6 = 12번
A가 2번을 고르면  A 합 {2: 6}, B 합 {1: 4, 6: 2}
                  B가 1일 때만 이김 -> 6 × 4 = 24번
```

24번 이기는 쪽이 확률이 높으므로 답은 [2]입니다.

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

1. combinations로 A가 가질 주사위 묶음을 모두 만듭니다.
2. A 묶음과 B 묶음 각각 "합 → 나오는 경우의 수" 딕셔너리를 만듭니다.
3. B의 합을 정렬하고 누적 개수를 만들어 두면, A의 합 s보다 작은 B의 경우 수를 bisect_left로 바로 찾습니다.
4. A의 각 합마다 (A가 그 합이 나오는 경우 수) × (B가 더 작은 경우 수)를 더하면 승리 횟수입니다.

### 🐍 Python 코드

```python
from bisect import bisect_left
from itertools import combinations


def sum_counts(dice, chosen):
    counts = {0: 1}
    for index in chosen:
        next_counts = {}
        for total, ways in counts.items():
            for face in dice[index]:
                next_counts[total + face] = next_counts.get(total + face, 0) + ways
        counts = next_counts
    return counts


def solution(dice):
    n = len(dice)
    best_wins = -1
    best_group = None

    for group in combinations(range(n), n // 2):
        others = [index for index in range(n) if index not in group]
        a_counts = sum_counts(dice, group)
        b_counts = sum_counts(dice, others)

        b_totals = sorted(b_counts)
        b_prefix = [0]
        for total in b_totals:
            b_prefix.append(b_prefix[-1] + b_counts[total])

        wins = 0
        for total, ways in a_counts.items():
            smaller = b_prefix[bisect_left(b_totals, total)]
            wins += ways * smaller

        if wins > best_wins:
            best_wins = wins
            best_group = group

    return [index + 1 for index in best_group]
```

### 📖 코드 해설

sum_counts는 주사위를 하나씩 더하면서 합의 분포를 넓힙니다. 처음에는 합 0이 한 가지뿐이고 주사위 하나를 더할 때마다 기존 합 total에 면 face를 더한 경우를 ways만큼 늘립니다. get(key, 0)은 키가 없으면 0을 돌려줍니다.

b_prefix[i]는 b_totals에서 앞의 i개 합이 나오는 경우 수의 합입니다. bisect_left(b_totals, total)은 total보다 작은 합이 몇 종류인지 알려 주므로, b_prefix의 그 위치가 "B가 total보다 작게 나오는 경우 수"입니다. 같은 합은 비긴 것이라 세지 않습니다.

모든 묶음에서 굴리는 경우의 총수는 똑같습니다. 그래서 확률 대신 승리 횟수를 비교해도 순위가 같습니다.

```text
B 합       1  6
경우 수    4  2
누적    0  4  6
A 합 2 -> bisect_left = 1 -> 누적[1] = 4
```

### ⏱️ 시간 복잡도

주사위 수를 n, 한 사람의 합 종류 수를 S라 합니다. 묶음은 C(n, n/2)개이고 묶음마다 분포를 만드는 데 O(n × S × 6), 정렬과 이분 탐색에 O(S log S)가 듭니다. 면의 값이 100 이하라 S는 500을 넘지 않습니다. n = 10이면 묶음이 252개라 충분히 빠릅니다.

### 💾 공간 복잡도

분포 딕셔너리와 누적 리스트가 O(S)입니다.

## ⚠️ 실수하기 쉬운 점

- A의 경우와 B의 경우를 모두 짝지어 비교하면 묶음마다 6ⁿ번 비교해 시간이 부족합니다.
- bisect_right를 쓰면 같은 합(비김)까지 승리로 셉니다.
- 돌려주는 번호는 0부터가 아니라 1부터입니다.

## ✅ 배운 것

경우의 수가 많을 때는 같은 결과끼리 묶어 개수로 다루면 비교 횟수가 크게 줄어듭니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] bisect_left와 bisect_right의 차이를 작은 리스트로 확인하기

## 🚀 이어 풀어 볼 문제

- [불량 사용자](https://school.programmers.co.kr/learn/courses/30/lessons/64064) (`64064`) — 고를 수 있는 조합을 모두 만들어 확인합니다.
- [입국심사](https://school.programmers.co.kr/learn/courses/30/lessons/43238) (`43238`) — 정렬된 범위에서 경계를 찾는 이분 탐색을 복습합니다.
