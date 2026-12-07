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
