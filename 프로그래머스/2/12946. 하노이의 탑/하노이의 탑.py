def solution(n):
    answer = []

    def tower(start, mid, end, n):
        if n == 1:
            answer.append([start, end])
            return

        tower(start, end, mid, n-1)
        answer.append([start, end])
        tower(mid, start, end, n-1)

    tower(1, 2, 3, n)

    return answer