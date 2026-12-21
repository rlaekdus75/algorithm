def solution(elements):
    n = len(elements)
    elements = elements * 2
    answer = set()

    for i in range(n):
        total = 0

        for j in range(i, i + n):
            total += elements[j]
            answer.add(total)

    return len(answer)