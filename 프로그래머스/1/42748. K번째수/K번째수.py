def solution(array, commands):
    answer = []

    for i, j, k in commands:
        num = array[i-1:j]
        num.sort()
        answer.append(num[k-1])

    return answer
