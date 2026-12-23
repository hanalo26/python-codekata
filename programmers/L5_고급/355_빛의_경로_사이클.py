# 빛의 경로 사이클
# 프로그래머스 L5 (고급)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/86052
# 알고리즘: 시뮬레이션, 그래프
# 작성자: 백하은
# 작성일: 2026. 12. 23. 19:54:46

"""
[조건]
S: 직진
L: 좌회전
R: 우회전
==
(1) grid: 문자열 배열이고, 행과 열의 크기는 최대 500
(2) 격자의 끝을 넘어가면 반대편 끝에서 다시 나오는 구조
(3) 사이클의 길이 = 빛이 이동한 횟수
(4) 사이클의 길이를 오름차순으로 정렬한 리스트로 출력
(5) 같은 칸이라도 방향이 다르면 다른 경로 → 방문 체크는 (r, c, d) 단위로 count

"""

def solution(grid):
    # grid의 크기
    rows = len(grid)
    cols = len(grid[0])
    
    # 이동 방향키 (시계방향 순서대로 나열)
    # - (-1,0) : 위
    # - (0,1) : 오른쪽
    # - (1,0) : 아래
    # - (0,-1) : 왼쪽
    dr = [-1, 0, 1, 0]
    dc = [0, 1, 0, -1]
    
    # (r,c) 위치에서 d 방향으로 빛이 이동할 때, 해당 경로의 빛을 카운트했는지 check
    visited = [[[False] * 4 for _ in range(cols)] for _ in range(rows)]
    answer = []
    
    # 빛의 경로 사이클 시작
    for sr in range(rows):
        for sc in range(cols):
            for sd in range(4):
                # 해당 경로에 대한 추적을 했는지 확인
                if visited[sr][sc][sd]:
                    continue
                    
                # 추적하지 않은 사이클이었다면?
                r, c, d = sr, sc, sd
                # 빛의 경로 사이클의 길이(length)
                length = 0
                
                while not visited[r][c][d]:
                    visited[r][c][d] = True
                    length += 1
                    
                    # 빛의 이동 (격자 끝을 넘으면 반대편으로 이동하도록 설정)
                    r = (r + dr[d]) % rows
                    c = (c + dc[d]) % cols
                    
                    # 도착한 칸의 문자에 따라 방향 전환
                    if grid[r][c] == 'L':
                        d = (d+3)%4 # 방향을 반시계 방향으로 90도
                    elif grid[r][c] == 'R':
                        d = (d+1)%4 # 방향을 시계방향으로 90도
                # 각 경로의 빛의 사이클 길이 측정 종료
                answer.append(length)
                
    return sorted(answer)