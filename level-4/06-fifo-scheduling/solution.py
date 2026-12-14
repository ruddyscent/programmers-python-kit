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
