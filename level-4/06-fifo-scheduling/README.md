# 🧩 선입 선출 스케줄링

- Programmers ID: 12920
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/12920
- Level: 3
- Source: 연습문제
- Stage: Level 4 Core 06
- Prerequisites: Level 3 11 입국심사, 몫과 나머지
- Core concepts: 시간에 대한 이분 탐색, 마지막 순간만 따로 보기

## 🎯 이 문제에서 배우는 것

이분 탐색으로 "언제"를 먼저 찾고 그 순간만 자세히 들여다봐 "누가"를 구합니다.

## 🔎 문제 핵심

코어마다 작업 하나를 처리하는 시간이 다릅니다. 작업 n개를 순서대로 처리하는데, 비어 있는 코어가 바로 다음 작업을 가져갑니다. 여러 코어가 동시에 비면 번호가 작은 코어가 먼저 가져갑니다. 마지막 작업을 처리하는 코어의 번호를 돌려줍니다.

## 💭 먼저 생각해 보기

처리 시간이 c인 코어는 시각 0, c, 2c, ...에 작업을 시작합니다. 시각 T까지(T 포함) 이 코어가 시작한 작업은 몇 개일까요? 모든 코어를 더하면 시각 T까지 시작한 작업 수를 계산할 수 있습니다.

## 🧪 예제 이해하기

n = 7, cores = [2, 3]입니다.

```text
시각    0    2    3    4    6
코어 1  1    3         5    6
코어 2  2         4         7
```

시각 6에 코어 1과 코어 2가 함께 비어 6번은 코어 1, 7번은 코어 2가 가져갑니다. 답은 2입니다.

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

started_jobs(T) = 모든 코어의 T // c + 1의 합은 시각 T까지 시작한 작업 수입니다. T가 커지면 이 값도 커지므로, 이 값이 처음으로 n 이상이 되는 시각 T를 이분 탐색으로 찾습니다. 마지막 작업은 그 시각 T에 시작합니다.

시각 T 직전까지 시작한 작업은 started_jobs(T - 1)개입니다. 남은 작업 수만큼 시각 T에 비는 코어(T % c == 0)를 번호 순으로 세면 마지막 작업의 코어가 나옵니다.

### 🐍 Python 코드

```python
def solution(n, cores):
    if n <= len(cores):
        return n

    def started_jobs(time):
        total = 0
        for core_time in cores:
            total += time // core_time + 1
        return total

    low = 0
    high = max(cores) * n
    while low < high:
        middle = (low + high) // 2
        if started_jobs(middle) >= n:
            high = middle
        else:
            low = middle + 1

    last_time = low
    remaining = n - started_jobs(last_time - 1)
    for number, core_time in enumerate(cores, start=1):
        if last_time % core_time == 0:
            remaining -= 1
            if remaining == 0:
                return number
```

### 📖 코드 해설

시각 0에는 모든 코어가 한 개씩 시작하므로, 작업 수가 코어 수 이하면 n번 코어가 마지막 작업을 가져갑니다.

그 외에는 last_time이 1 이상입니다. started_jobs(last_time - 1)은 그 직전 시각까지 시작한 작업 수라 n보다 작습니다. 남은 remaining개는 모두 last_time에 시작합니다. enumerate(cores, start=1)은 코어 번호를 1부터 붙여 줍니다.

가장 작은 시각을 찾으므로 Level 3 11번처럼 조건을 만족하면 high = middle로 줄입니다. 가장 느린 코어 하나만 일해도 max(cores) × n 안에는 끝나므로 이 값을 상한으로 정했습니다.

### ⏱️ 시간 복잡도

코어 수를 C, 처리 시간의 최댓값을 V라 합니다. started_jobs가 O(C)이고 O(log(V × n))번 부르므로 O(C log(V × n))입니다.

### 💾 공간 복잡도

변수 몇 개만 사용하므로 O(1)입니다.

## ⚠️ 실수하기 쉬운 점

- 시각을 1씩 늘리며 흉내 내면 마지막 시각이 수억까지 커질 수 있어 느립니다.
- 시각 0에 모든 코어가 동시에 시작하므로 T // c에 1을 더해야 합니다.

## ✅ 배운 것

이분 탐색으로 결과가 나오는 순간을 찾은 뒤, 그 순간에 일어나는 일만 직접 셉니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] 작업 수가 코어 수 이하일 때를 확인하기

## 🚀 이어 풀어 볼 문제

- [입국심사](https://school.programmers.co.kr/learn/courses/30/lessons/43238) (`43238`) — 시간을 이분 탐색해 처리 가능한 사람 수를 셉니다.
- [디스크 컨트롤러](https://school.programmers.co.kr/learn/courses/30/lessons/42627) (`42627`) — 작업 순서를 힙으로 정하는 모의실행과 비교합니다.
