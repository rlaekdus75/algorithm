def solution(skill, skill_trees):
    answer = 0
    for i in skill_trees:
        pos=True
        current=0

        for k in range(len(i)):
            if i[k] not in skill:
                continue

            if i[k]==skill[current]:
                current+=1
            else:
                pos=False
                break

        if pos:
            answer+=1

    return answer