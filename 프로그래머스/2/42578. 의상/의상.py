def solution(clothes):
    answer = 1
    d = {}
    for c in clothes:
        d[c[1]] = d.get(c[1], 0) + 1
        
    for i in d:
        answer *= (d.get(i) + 1)
    
    return answer - 1