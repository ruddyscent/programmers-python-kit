# 🧩 무지의 먹방 라이브

- Programmers ID: 42891
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/42891
- Level: 4
- Source: 2019 KAKAO BLIND RECRUITMENT
- Stage: Level 4 Core 01
- Prerequisites: Level 3 정렬, 튜플 정렬, 나머지 연산
- Core concepts: 한 바퀴씩 묶어서 건너뛰기, 정렬 후 층별 계산

## 🎯 이 문제에서 배우는 것

하나씩 흉내 내면 너무 오래 걸리는 과정을 "한 바퀴씩" 묶어서 한꺼번에 계산하는 방법을 배웁니다.

## 🔎 문제 핵심

음식 번호 1번부터 차례대로 1초에 한 입씩 먹고 다 먹은 음식은 건너뜁니다. food_times[i]는 i + 1번 음식을 다 먹는 데 걸리는 시간입니다. k초가 지난 순간 방송이 멈추는데, 다시 시작하면 몇 번 음식을 먹어야 하는지 돌려줍니다. 남은 음식이 없으면 -1입니다.

## 💭 먼저 생각해 보기

k가 최대 2 × 10¹³입니다. 1초씩 따라가면 끝나지 않습니다. 남은 음식이 3개라면 한 바퀴를 도는 데 몇 초가 걸릴까요? 가장 빨리 끝나는 음식이 사라질 때까지 몇 바퀴를 한꺼번에 돌 수 있을까요?

## 🧪 예제 이해하기

food_times = [2, 4, 1], k = 4입니다.

```text
1초  1번 먹음  남은 시간 [1, 4, 1]
2초  2번 먹음  남은 시간 [1, 3, 1]
3초  3번 먹음  남은 시간 [1, 3, 0]  3번 끝
4초  1번 먹음  남은 시간 [0, 3, 0]  1번 끝
```

4초 뒤에 남은 음식은 2번뿐이므로 답은 2입니다. 같은 음식 목록에서 k = 7이면 7초 안에 음식 7초 분량을 모두 먹으므로 -1입니다.

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

음식을 먹는 시간 순으로 정렬합니다. 가장 짧은 음식이 t초라면, 그 음식이 끝날 때까지 모든 음식을 똑같이 t번씩 먹습니다. 걸리는 시간은 t × (남은 음식 수)입니다. 이 시간이 k 이하라면 한꺼번에 빼고 그 음식을 지웁니다. 다음 음식부터는 이미 먹은 만큼을 빼고 같은 계산을 합니다.

더 뺄 수 없는 순간이 오면, 남은 음식들은 모두 한 바퀴 이상 남아 있습니다. 남은 음식을 번호 순으로 세우고 k % (남은 음식 수)번째 음식을 고르면 됩니다.

### 🐍 Python 코드

```python
def solution(food_times, k):
    if sum(food_times) <= k:
        return -1

    foods = sorted((time, number) for number, time in enumerate(food_times, start=1))
    index = 0
    eaten_per_food = 0
    remaining = len(foods)

    while True:
        time = foods[index][0]
        round_cost = (time - eaten_per_food) * remaining
        if round_cost > k:
            break
        k -= round_cost
        eaten_per_food = time
        index += 1
        remaining -= 1

    left_numbers = sorted(number for _, number in foods[index:])
    return left_numbers[k % remaining]
```

### 📖 코드 해설

음식 시간의 합이 k 이하라면 k초 안에 모두 먹으므로 바로 -1을 돌려줍니다. 이 확인 덕분에 반복문에서 모든 음식이 사라지는 일이 없습니다.

foods는 (시간, 번호) 튜플을 시간 순으로 정렬한 리스트입니다. 튜플은 첫 값부터 비교하므로 시간이 짧은 음식이 앞에 옵니다. eaten_per_food는 지금까지 남아 있는 모든 음식에서 똑같이 먹은 양입니다. 다음으로 짧은 음식이 끝나려면 time - eaten_per_food번을 더 돌아야 합니다.

```text
정렬   (1,3) (2,1) (4,2)     k = 4
층 1   (1 - 0) × 3 = 3초     k = 1, 3번 음식 끝
층 2   (2 - 1) × 2 = 2초     2 > 1 이므로 멈춤
남은 번호 [1, 2]에서 1 % 2 = 1번째 -> 2번 음식
```

시간이 같은 음식이 여러 개면 두 번째 음식의 round_cost는 0이 되어 함께 지워집니다.

### ⏱️ 시간 복잡도

음식 수를 N이라 합니다. 정렬이 O(N log N), 층을 지우는 반복이 O(N), 남은 번호 정렬이 O(N log N)이라 전체 O(N log N)입니다. k의 크기와는 상관이 없습니다.

### 💾 공간 복잡도

정렬한 튜플 리스트와 남은 번호 리스트가 O(N)입니다.

## ⚠️ 실수하기 쉬운 점

- round_cost가 k와 같을 때도 한꺼번에 빼야 합니다. 그 음식이 정확히 끝난 뒤 다음 음식부터 먹게 됩니다.
- 마지막에는 시간 순이 아니라 번호 순으로 다시 정렬해야 합니다.
- 1초씩 흉내 내는 풀이는 작은 입력에서는 맞지만 효율성 테스트를 통과하지 못합니다.

## ✅ 배운 것

똑같이 반복되는 구간을 찾으면 그 구간 전체를 곱셈 한 번으로 건너뛸 수 있습니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] 시간이 같은 음식이 여러 개일 때 층 계산이 어떻게 되는지 확인하기

## 🚀 이어 풀어 볼 문제

- [야근 지수](https://school.programmers.co.kr/learn/courses/30/lessons/12927) (`12927`) — 큰 값부터 줄이는 과정을 정렬과 힙으로 다룹니다.
- [디스크 컨트롤러](https://school.programmers.co.kr/learn/courses/30/lessons/42627) (`42627`) — 시간 흐름을 한 단계씩이 아니라 사건 단위로 건너뜁니다.
