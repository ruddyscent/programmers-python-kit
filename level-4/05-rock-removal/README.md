# 🧩 징검다리

- Programmers ID: 43236
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/43236
- Level: 4
- Source: 코딩테스트 고득점 Kit 이분탐색
- Stage: Level 4 Core 05
- Prerequisites: Level 3 11 입국심사, 12 징검다리 건너기
- Core concepts: 가장 작은 간격의 최댓값, 그리디 확인 함수

## 🎯 이 문제에서 배우는 것

"최솟값을 최대로" 만드는 문제를 답을 정해 두고 확인하는 이분 탐색으로 바꿉니다.

## 🔎 문제 핵심

출발 지점은 0, 도착 지점은 distance이고 그 사이에 바위들이 있습니다. 바위 n개를 없앤 뒤 이웃한 지점 사이의 거리 중 가장 작은 값을 봅니다. 어떤 바위를 없애느냐에 따라 이 값이 달라지는데, 그 최댓값을 돌려줍니다.

## 💭 먼저 생각해 보기

바위 5만 개 중 n개를 고르는 경우는 셀 수 없이 많습니다. 반대로 "모든 간격을 최소 d 이상으로 만들려면 바위를 몇 개 없애야 하나?"는 앞에서부터 한 번 훑으면 셀 수 있지 않을까요?

## 🧪 예제 이해하기

distance = 10, rocks = [3, 4, 8], n = 1입니다.

```text
지점      0   3 4   8   10
간격        3  1  4   2
```

간격이 2 이상이 되려면 4를 없애면 됩니다. 0, 3, 8, 10의 간격은 3, 5, 2라서 가장 작은 간격이 2입니다. 3 이상으로 만들려면 바위 두 개를 없애야 해서 불가능합니다. 답은 2입니다.

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

간격의 하한 min_gap을 정하고 앞에서부터 직전에 남긴 지점과의 거리가 min_gap보다 작으면 그 바위를 없앱니다. 없앤 개수가 n 이하면 min_gap은 가능한 값입니다. min_gap이 커질수록 없애야 할 바위가 늘어나므로, 가능한 가장 큰 min_gap을 이분 탐색으로 찾습니다.

### 🐍 Python 코드

```python
def solution(distance, rocks, n):
    points = sorted(rocks)
    points.append(distance)

    def removed_count(min_gap):
        removed = 0
        previous = 0
        for point in points:
            if point - previous < min_gap:
                removed += 1
            else:
                previous = point
        return removed

    low = 1
    high = distance
    while low < high:
        middle = (low + high + 1) // 2
        if removed_count(middle) <= n:
            low = middle
        else:
            high = middle - 1
    return low
```

### 📖 코드 해설

rocks는 정렬되어 있지 않으므로 sorted로 새 리스트를 만들고 도착 지점을 붙입니다. 입력 리스트는 바꾸지 않습니다.

removed_count는 previous(마지막으로 남긴 지점)에서 너무 가까운 바위를 없앱니다. 가까운 바위를 남기면 그 뒤의 간격도 줄어들 뿐이라, 앞에서부터 없애는 선택이 손해가 없습니다. 도착 지점이 previous와 너무 가까울 때도 개수를 하나 셉니다. 도착 지점은 없앨 수 없지만 대신 previous 바위를 없앤 것으로 생각하면 없애는 개수는 같습니다.

가장 큰 답을 찾으므로 Level 3 12번처럼 middle을 올림으로 계산하고 가능하면 low = middle로 옮깁니다. 간격은 1 이상 distance 이하라서 범위를 1부터 distance까지로 잡았습니다.

### ⏱️ 시간 복잡도

바위 수를 N이라 합니다. 정렬이 O(N log N), 확인 함수가 O(N)이고 O(log distance)번 부르므로 전체 O(N log N + N log distance)입니다.

### 💾 공간 복잡도

정렬한 지점 리스트가 O(N)입니다.

## ⚠️ 실수하기 쉬운 점

- 바위를 정렬하지 않으면 간격 계산이 틀립니다.
- 도착 지점과의 간격도 확인해야 합니다.
- n이 바위 수와 같으면 모든 바위를 없애므로 답은 distance입니다.

## ✅ 배운 것

"가장 작은 값을 최대로"는 답 d를 정하고 "d가 가능한가"를 그리디로 확인하는 이분 탐색으로 풀립니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] 바위를 모두 없애는 경우를 손으로 확인하기

## 🚀 이어 풀어 볼 문제

- [징검다리 건너기](https://school.programmers.co.kr/learn/courses/30/lessons/64062) (`64062`) — 가장 큰 답을 찾는 이분 탐색을 다시 연습합니다.
- [입국심사](https://school.programmers.co.kr/learn/courses/30/lessons/43238) (`43238`) — 가장 작은 답을 찾는 이분 탐색과 비교합니다.
