# 🧩 n + 1 카드게임

- Programmers ID: 258707
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/258707
- Level: 3
- Source: 2024 KAKAO WINTER INTERNSHIP
- Stage: Level 4 Core 02
- Prerequisites: 집합, 짝 찾기(합이 정해진 두 수), 그리디
- Core concepts: 선택을 미루는 그리디, 비용이 작은 선택부터 쓰기

## 🎯 이 문제에서 배우는 것

지금 당장 결정하지 않고 "필요해질 때 그때 고른다"는 방식으로 그리디를 설계합니다.

## 🔎 문제 핵심

카드는 1부터 n까지 한 장씩 있고 cards 순서대로 뽑습니다. 처음에 n/3장을 손에 들고 동전 coin개로 시작합니다. 매 라운드에 카드 두 장을 뽑고 각 카드는 동전 1개를 내고 가지거나 그냥 버립니다. 그다음 손에서 합이 n + 1인 두 장을 내야 다음 라운드로 갑니다. 낼 수 없거나 더 뽑을 카드가 없으면 게임이 끝납니다. 도달할 수 있는 가장 큰 라운드 번호를 돌려줍니다.

## 💭 먼저 생각해 보기

뽑은 카드를 가질지 말지를 뽑는 순간 정하면 경우가 너무 많습니다. 뽑은 카드를 "나중에 동전을 내고 가질 수 있는 후보"로 모아 두면 어떨까요? 후보는 이미 지나간 라운드에 뽑았어도 그때 동전을 낸 것으로 생각할 수 있습니다.

## 🧪 예제 이해하기

coin = 1, cards = [1, 2, 5, 3, 6, 4], n = 6이라 합이 7인 짝을 찾습니다.

```text
시작      손 {1, 2}        후보 {}
라운드 1  5, 3을 후보로    후보 {5, 3}
          손끼리 짝 없음 -> 손 2 + 후보 5 (동전 1개)  남은 동전 0
라운드 2  6, 4를 후보로    손 {1}, 후보 {3, 6, 4}
          짝 1+6은 동전 1개, 3+4는 동전 2개가 필요 -> 끝
```

라운드 2에서 멈추므로 답은 2입니다.

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

손(hand)과 후보(waiting) 두 집합을 둡니다. 매 라운드에 뽑은 두 장은 일단 후보에 넣습니다. 짝을 낼 때는 비용이 작은 것부터 시도합니다.

1. 손 + 손: 동전 0개
2. 손 + 후보: 동전 1개
3. 후보 + 후보: 동전 2개

어느 짝을 쓰든 라운드는 하나씩만 늘어나므로, 동전을 아끼는 선택이 뒤에서 손해 보는 일이 없습니다.

### 🐍 Python 코드

```python
def solution(coin, cards):
    n = len(cards)
    target = n + 1
    hand = set(cards[:n // 3])
    waiting = set()
    position = n // 3
    round_number = 1

    def take_pair(first, second):
        for card in first:
            partner = target - card
            if partner in second:
                first.remove(card)
                second.remove(partner)
                return True
        return False

    while position < n:
        waiting.add(cards[position])
        waiting.add(cards[position + 1])
        position += 2

        if take_pair(hand, hand):
            pass
        elif coin >= 1 and take_pair(hand, waiting):
            coin -= 1
        elif coin >= 2 and take_pair(waiting, waiting):
            coin -= 2
        else:
            break
        round_number += 1

    return round_number
```

### 📖 코드 해설

take_pair(first, second)는 first의 카드와 짝이 되는 카드가 second에 있는지 찾고 찾으면 두 장을 지운 뒤 True를 돌려줍니다. 집합의 in 검사는 평균 O(1)입니다. 찾자마자 return하므로 반복 중인 집합을 지운 뒤 다시 돌지 않습니다.

n + 1은 홀수라서 같은 카드 두 장이 짝이 되는 일은 없습니다. 그래서 take_pair(hand, hand)를 불러도 한 장을 두 번 쓰지 않습니다. 조건이 `if ...: pass`인 첫 줄은 "동전 없이 낼 수 있으면 그대로 다음 라운드로 간다"는 뜻입니다.

round_number는 1에서 시작합니다. 짝을 낼 때마다 1씩 늘고 카드가 떨어지거나 짝이 없으면 그 라운드 번호를 돌려줍니다.

### ⏱️ 시간 복잡도

카드 수를 n이라 합니다. 라운드는 최대 n/3번이고 take_pair는 집합 크기만큼 돌아 O(n)입니다. 전체 O(n²)이며 n < 1,000이라 충분히 빠릅니다.

### 💾 공간 복잡도

손과 후보 집합이 O(n)입니다.

## ⚠️ 실수하기 쉬운 점

- 뽑은 즉시 가질지 정하는 완전탐색은 경우의 수가 4^(라운드 수)로 늘어납니다.
- 동전이 부족한데 후보 카드를 쓰지 않도록 coin 조건을 먼저 확인합니다.
- 더 뽑을 카드가 없으면 그 라운드에서 끝나므로 반복 조건은 position < n입니다.

## ✅ 배운 것

선택을 미뤄 두고 필요할 때 가장 싼 방법부터 쓰면, 많은 경우를 따지지 않고도 최선을 고를 수 있습니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] 동전이 0개일 때와 충분히 많을 때 결과가 어떻게 달라지는지 확인하기

## 🚀 이어 풀어 볼 문제

- [구명보트](https://school.programmers.co.kr/learn/courses/30/lessons/42885) (`42885`) — 두 개씩 짝을 짓는 그리디를 복습합니다.
- [숫자 게임](https://school.programmers.co.kr/learn/courses/30/lessons/12987) (`12987`) — 정렬과 그리디로 짝을 고르는 다른 상황입니다.
