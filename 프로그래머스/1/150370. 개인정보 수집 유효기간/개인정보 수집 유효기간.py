def calc_date(today, privacy_date, term_duration):
    ty, tm, td = map(int, today.split("."))
    py, pm, pd = map(int, privacy_date.split("."))
    
    diff = (ty - py) * 12 * 28 + (tm - pm) * 28 + (td - pd)
    if diff < term_duration * 28:
        # 안전
        return False
    else:
        # 파기
        return True
    
    
    

def solution(today, terms, privacies):
    answer = []
    _term = {}
    for t in terms:
        term_type, term_duration = t.split()
        _term[term_type] = int(term_duration)
    
    
    for i, p in enumerate(privacies):
        privacy_date, term_type = p.split()
        if calc_date(today, privacy_date, _term.get(term_type)):
            answer.append(i + 1)
        
    return answer