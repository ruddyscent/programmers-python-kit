# 🧩 쿠키 구입

- Programmers ID: 49995
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/49995
- Level: 4
- Source: Summer/Winter Coding(~2018)
- Stage: Level 4 Core 04
- Prerequisites: Level 3 두 포인터, 연속 구간의 합
- Core concepts: 가운데에서 바깥으로 넓히는 두 포인터

## 🎯 이 문제에서 배우는 것

경계 하나를 정해 두고 양쪽 구간을 번갈아 넓히는 두 포인터를 배웁니다.

## 🔎 문제 핵심

과자 바구니가 한 줄로 놓여 있고 cookie[i]는 i + 1번 바구니의 과자 수입니다. 첫째 아들은 l번부터 m번까지, 둘째 아들은 m + 1번부터 r번까지 바구니를 받습니다. 두 아들이 받는 과자 수가 같아야 합니다. 이런 방법 중 한 아들이 받는 과자 수의 최댓값을 구하고 방법이 없으면 0을 돌려줍니다.

## 💭 먼저 생각해 보기

l, m, r을 모두 고르면 O(N³)개의 경우가 있습니다. 경계 m을 하나 정하면 왼쪽 합과 오른쪽 합을 비교하면서 작은 쪽만 늘려 가면 되지 않을까요?

## 🧪 예제 이해하기

cookie = [2, 1, 1, 3, 1]입니다. 경계를 세 번째와 네 번째 바구니 사이에 둡니다.

```text
왼쪽 [1]          합 1   오른쪽 [3]      합 3   왼쪽이 작음 -> 왼쪽 넓힘
왼쪽 [1, 1]       합 2   오른쪽 [3]      합 3   왼쪽이 작음 -> 왼쪽 넓힘
왼쪽 [2, 1, 1]    합 4   오른쪽 [3]      합 3   오른쪽이 작음 -> 오른쪽 넓힘
왼쪽 [2, 1, 1]    합 4   오른쪽 [3, 1]   합 4   같음 -> 4
```

왼쪽이 이미 첫 바구니까지 닿았으므로 이 경계는 여기서 끝납니다. 다른 경계에서는 4보다 큰 답이 나오지 않아 답은 4입니다.

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

경계 middle마다 left = middle, right = middle + 1에서 시작합니다. 두 합이 같으면 답을 갱신하고 왼쪽 합이 작거나 같으면 왼쪽을 한 칸 넓히고 오른쪽 합이 작으면 오른쪽을 넓힙니다. 넓혀야 할 쪽이 끝에 닿으면 멈춥니다.

### 🐍 Python 코드

```python
def solution(cookie):
    n = len(cookie)
    best = 0

    for middle in range(n - 1):
        left = middle
        right = middle + 1
        left_sum = cookie[left]
        right_sum = cookie[right]

        while True:
            if left_sum == right_sum:
                best = max(best, left_sum)
            if left_sum <= right_sum and left > 0:
                left -= 1
                left_sum += cookie[left]
            elif left_sum > right_sum and right < n - 1:
                right += 1
                right_sum += cookie[right]
            else:
                break

    return best
```

### 📖 코드 해설

과자 수는 모두 1 이상이라 구간을 넓히면 합이 반드시 커집니다. 그래서 작은 쪽을 넓혀야만 두 합이 같아질 수 있습니다. 합이 같을 때는 왼쪽을 넓혀 더 큰 답을 찾아봅니다.

멈추는 경우는 두 가지입니다. 왼쪽 합이 작거나 같은데 왼쪽이 이미 0번이면, 오른쪽을 넓혀도 차이가 더 벌어집니다. 오른쪽 합이 작은데 오른쪽이 이미 끝이면, 왼쪽을 넓혀도 차이가 벌어집니다. 두 경우 모두 이 경계에서는 더 볼 것이 없습니다.

### ⏱️ 시간 복잡도

바구니 수를 N이라 합니다. 경계가 N - 1개이고 경계마다 left와 right가 합쳐서 최대 N칸 움직이므로 O(N²)입니다. N이 2,000이라 약 400만 번 안팎입니다.

### 💾 공간 복잡도

변수 몇 개만 사용하므로 O(1)입니다.

## ⚠️ 실수하기 쉬운 점

- 누적합을 쓰더라도 l, m, r을 모두 고르는 O(N³) 풀이는 효율성 테스트에서 느립니다.
- 합이 같을 때 바로 멈추면 더 넓혀서 생기는 큰 답을 놓칩니다.

## ✅ 배운 것

값이 모두 양수인 구간에서는 "작은 쪽을 키운다"는 규칙 하나로 두 포인터를 움직일 수 있습니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] 바구니가 하나뿐일 때 0이 나오는지 확인하기

## 🚀 이어 풀어 볼 문제

- [보석 쇼핑](https://school.programmers.co.kr/learn/courses/30/lessons/67258) (`67258`) — 한쪽 방향으로 움직이는 두 포인터와 비교합니다.
- [연속 펄스 부분 수열의 합](https://school.programmers.co.kr/learn/courses/30/lessons/161988) (`161988`) — 연속 구간의 합을 다루는 다른 방법입니다.
