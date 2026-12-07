# 🧩 봉인된 주문

- Programmers ID: 389481
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/389481
- Level: 3
- Source: 2025 프로그래머스 코드챌린지 2차 예선
- Stage: Level 4 Core 10
- Prerequisites: 진법 변환, ord와 chr, 정렬
- Core concepts: 순서를 번호로 바꾸기, 0이 없는 26진법

## 🎯 이 문제에서 배우는 것

"길이 순, 같은 길이는 사전순"으로 늘어선 문자열의 순서를 숫자 번호로 바꾸고 번호를 다시 문자열로 되돌리는 방법을 배웁니다.

## 🔎 문제 핵심

알파벳 소문자로 된 1~11글자 주문이 모두 길이 순, 같은 길이는 사전순으로 놓여 있습니다. bans에 적힌 주문은 지워졌습니다. 남은 주문 중 n번째 주문을 돌려줍니다. n은 최대 10¹⁵입니다.

## 💭 먼저 생각해 보기

순서는 a, b, ..., z, aa, ab, ..., az, ba, ...입니다. 엑셀의 열 이름(A, B, ..., Z, AA, AB, ...)과 같은 순서입니다. "ab"는 몇 번째 주문일까요? 반대로 28번째 주문은 무엇일까요?

## 🧪 예제 이해하기

n = 5, bans = ["b", "d"]입니다.

```text
전체 순서   a  b  c  d  e  f  g
번호        1  2  3  4  5  6  7
지운 뒤     a     c     e  f  g
남은 순서   1     2     3  4  5
```

남은 주문 중 다섯 번째는 "g"입니다. 지운 번호 2와 4가 모두 5 이하라서 원래 순서 번호 5 + 2 = 7이 답의 번호입니다.

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

a를 1, b를 2, ..., z를 26으로 보면 주문의 번호는 "0이 없는 26진법" 수와 같습니다. "ab"는 1 × 26 + 2 = 28번째입니다.

지운 주문의 번호를 정렬해 작은 것부터 봅니다. 지운 번호가 지금의 n 이하이면, 남은 주문에서 n번째는 원래 순서에서 한 칸 뒤로 밀립니다. 그래서 n을 1 늘립니다. 마지막으로 n을 다시 주문 문자열로 바꿉니다.

### 🐍 Python 코드

```python
def spell_to_order(spell):
    order = 0
    for char in spell:
        order = order * 26 + (ord(char) - ord("a") + 1)
    return order


def order_to_spell(order):
    chars = []
    while order > 0:
        order -= 1
        chars.append(chr(ord("a") + order % 26))
        order //= 26
    return "".join(reversed(chars))


def solution(n, bans):
    banned_orders = sorted(spell_to_order(spell) for spell in bans)
    for banned in banned_orders:
        if banned <= n:
            n += 1
        else:
            break
    return order_to_spell(n)
```

### 📖 코드 해설

ord(char)는 문자의 코드 번호, chr(code)는 코드 번호의 문자입니다. ord(char) - ord("a") + 1은 a를 1, z를 26으로 바꿉니다.

order_to_spell에서 order -= 1을 먼저 하는 것이 핵심입니다. 이 진법에는 0을 뜻하는 글자가 없고 z가 26입니다. 1을 빼면 0~25로 바뀌어 보통의 % 26과 // 26을 쓸 수 있습니다.

```text
28 -> 27 % 26 = 1 -> 'b',  27 // 26 = 1
 1 ->  0 % 26 = 0 -> 'a',   0 // 26 = 0
뒤집기 -> "ab"
```

지운 번호를 오름차순으로 보므로, 한 번 n보다 큰 번호가 나오면 그 뒤의 번호도 모두 n보다 큽니다. n이 늘어날 때마다 다음 번호와 다시 비교하므로 연달아 밀리는 경우도 처리됩니다.

### ⏱️ 시간 복잡도

bans의 길이를 B라 합니다. 주문 길이는 11 이하라 번호 계산은 상수 시간이고 정렬이 O(B log B)라 전체 O(B log B)입니다.

### 💾 공간 복잡도

번호 리스트가 O(B)입니다.

## ⚠️ 실수하기 쉬운 점

- 보통의 26진법(a = 0)으로 계산하면 "a"와 "aa"가 같은 번호가 됩니다.
- 지운 주문을 정렬하지 않고 처리하면, 앞에서 n을 늘린 뒤에야 n 이하가 되는 번호를 놓칩니다.
- 1번부터 주문을 하나씩 세면 n이 10¹⁵라 끝나지 않습니다.

## ✅ 배운 것

순서가 규칙적인 목록은 원소를 번호로 바꾸어 계산하고 마지막에만 다시 원소로 되돌립니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] "z", "aa", "zz"의 번호를 손으로 계산하고 코드로 되돌려 보기

## 🚀 이어 풀어 볼 문제

- [모음사전](https://school.programmers.co.kr/learn/courses/30/lessons/84512) (`84512`) — 사전순 목록에서 단어의 위치를 셉니다.
- [\[PCCP 기출문제\] 4번 / 수식 복원하기](https://school.programmers.co.kr/learn/courses/30/lessons/340210) (`340210`) — 진법 변환을 더 깊게 다룹니다.
