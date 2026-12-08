# 리코쳇 로봇
# 프로그래머스 L5 (고급)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/169199
# 알고리즘: BFS
# 작성자: 백하은
# 작성일: 2026. 12. 08. 13:25:47

"""
[조건 정리]
1. 로봇은 상하좌우로 움직임
2. 로봇은 벽이나 장애물에 부딪히기 전까지 한 방향으로 이동함
3. 구해야 하는 것
    (1) 목표지점에 정확히 멈추기 위해 움직여야 하는 횟수
    (2) 단, 도착할 수 없다면 -1 반환
"""
from collections import deque

def solution(board):
    # 게임판의 크기
    n = len(board)
    m = len(board[0])
    
    # R은 시작점, G는 목표지점, D는 장애물 위치
    for i in range(n):
        for j in range(m):
            if board[i][j] == 'R':
                start = (i,j)
            if board[i][j] == 'G':
                end = (i,j)
                
    # 상하좌우 이동을 위한 방향키
    directions = [
        (-1,0),
        (1,0),
        (0,-1),
        (0,1)
    ]
    
    # 로봇이 멈춘 위치 기록
    visit = {start}
    
    # (로봇의 현재 위치, 이동 횟수) 기록
    q = deque([(start,0)])
    
    # 로봇의 이동 시작!
    while q:
        # 로봇의 현재 위치와 이동횟수를 꺼낼 것
        (r,c), cnt = q.popleft()
        
        # 꺼낸 좌표가 목표지점인지 확인
        if (r,c) == end:
            return cnt
        
        # 목표지점이 아니라면?
        for dr, dc in directions:
            # 일단 이동하기 전 위치 기록
            nr = r
            nc = c
            
            # 이동해도 되는지 확인
            while 0 <= nr + dr < n and 0 <= nc + dc < m and board[nr + dr][nc + dc] != "D":
                    nr = nr + dr
                    nc = nc + dc
            
            # 로봇이 이동한 좌표를 기록하고, q에 담기 (단, 방문이력이 없는 칸이어야 함)
            if (nr,nc) not in visit:
                visit.add((nr,nc))
                q.append(((nr,nc),cnt+1))
    
    # 로봇이 모든 이동을 마쳤음에도 목표지점에 도달하지 못한 경우
    return -1