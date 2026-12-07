def solution(alp, cop, problems):
    target_alp = max(problem[0] for problem in problems)
    target_cop = max(problem[1] for problem in problems)
    alp = min(alp, target_alp)
    cop = min(cop, target_cop)

    impossible = float("inf")
    time = [[impossible] * (target_cop + 1) for _ in range(target_alp + 1)]
    time[alp][cop] = 0

    for a in range(alp, target_alp + 1):
        for c in range(cop, target_cop + 1):
            now = time[a][c]
            if now == impossible:
                continue
            if a < target_alp and now + 1 < time[a + 1][c]:
                time[a + 1][c] = now + 1
            if c < target_cop and now + 1 < time[a][c + 1]:
                time[a][c + 1] = now + 1
            for alp_req, cop_req, alp_rwd, cop_rwd, cost in problems:
                if a >= alp_req and c >= cop_req:
                    next_a = min(a + alp_rwd, target_alp)
                    next_c = min(c + cop_rwd, target_cop)
                    if now + cost < time[next_a][next_c]:
                        time[next_a][next_c] = now + cost

    return time[target_alp][target_cop]
