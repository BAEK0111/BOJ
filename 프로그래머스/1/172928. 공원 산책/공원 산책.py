def solution(park, routes):    
    dirs = {'E':(0, 1), 'W':(0, -1), 'S':(1, 0), 'N':(-1, 0)}
    
    sy, sx = 0, 0
    ## 시작점 찾기
    for i in range(len(park)):
        for j in range(len(park[0])):
            if park[i][j] == 'S':
                sy, sx = i, j
                
                
    for r in routes:
        direction, distance = r.split(" ")
        distance = int(distance)
        dy, dx = dirs[direction]
        ok = True
        for k in range(1, distance + 1):
            ny, nx = sy + dy*k, sx + dx*k
            if not (0 <= ny < len(park) and 0 <= nx < len(park[0])) or park[ny][nx] == 'X':
                ok = False
                break
        if ok:
            sy, sx = sy + dy * distance, sx + dx * distance
    
    return [sy, sx]