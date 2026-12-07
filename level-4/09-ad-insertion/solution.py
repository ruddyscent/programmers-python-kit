def to_seconds(text):
    hours, minutes, seconds = map(int, text.split(":"))
    return hours * 3600 + minutes * 60 + seconds


def to_text(total):
    hours = total // 3600
    minutes = total % 3600 // 60
    seconds = total % 60
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


def solution(play_time, adv_time, logs):
    play = to_seconds(play_time)
    adv = to_seconds(adv_time)

    viewers = [0] * (play + 1)
    for log in logs:
        start_text, end_text = log.split("-")
        viewers[to_seconds(start_text)] += 1
        viewers[to_seconds(end_text)] -= 1
    for second in range(1, play + 1):
        viewers[second] += viewers[second - 1]

    window = sum(viewers[:adv])
    best = window
    best_start = 0
    for start in range(1, play - adv + 1):
        window += viewers[start + adv - 1] - viewers[start - 1]
        if window > best:
            best = window
            best_start = start

    return to_text(best_start)
