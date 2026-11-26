# 당구 연습
# 프로그래머스 L4 (중상)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/169198
# 알고리즘: 수학
# 작성자: 백하은
# 작성일: 2026. 11. 26. 12:31:04

"""
[변수별 의미]
- m : 당구대의 가로 길이
- n : 당구대의 세로 길이
- startX, startY : 머쓱이가 쳐야 하는 공이 놓인 위치의 x,y 좌표
- balls : 매 회마다 목표로 해야하는 공들의 위치 좌표를 나타내는 정수 쌍들이 들어있는 2차원 정수배열

[구해야 하는 것]
- 머쓱이가 친 공이 굴러간 거리의 최솟값의 제곱이 담긴 배열

[머쓱이가 친 공이 부딪히는 벽의 좌표]
- 벽에 튕겨 목표 공에 닿는 최단 경로 길이는 목표 공 (a, b)를 그 벽에 대칭 이동한 점의 (sym_x, sym_y)까지의 직선 거리와 같음
 - 이유
 : 벽을 거울처럼 보고 목표 공 (a, b)를 바깥으로 대칭 이동한 점을 (sym_x, sym_y)라고 하면, 
 벽에서 목표 공까지의 거리와 벽에서 대칭점까지의 거리가 같음 
 -> (startX, startY)에서 (sym_x, sym_y)까지 곧은 직선을 그으면 벽과 만나는 지점 P가 생김 
 -> 벽을 기준으로 접어 되돌리면 '내 공 -> P -> 목표 공'의 꺾인 길이 되고, 
 P에서 대칭점까지의 길이와 P에서 목표 공까지의 길이가 같으므로 전체 길이도 같아짐 
 -> 두 점 사이 가장 짧은 길은 직선이므로, (내 공)과 (대칭점) 사이의 직선 길이가 곧 그 벽에 한 번 맞고 목표 공에 닿는 최단 거리가 됨

"""

def solution(m, n, startX, startY, balls):
    answer = []
    
    for a, b in balls:
        min_dist_sq = float('inf')

        # 1. 왼쪽 벽(x = 0) 대칭: (-a, b)
        # 같은 가로선(startY == b)에 있고 목표 공이 내 공보다 왼쪽(a < startX)에 있으면 벽보다 공을 먼저 맞히므로 제외
        if not (startY == b and a < startX):
            dist_sq = (startX - (-a)) ** 2 + (startY - b) ** 2
            min_dist_sq = min(min_dist_sq, dist_sq)

        # 2. 오른쪽 벽(x = m) 대칭: (2*m - a, b)
        # 같은 가로선(startY == b)에 있고 목표 공이 내 공보다 오른쪽(a > startX)에 있으면 제외
        if not (startY == b and a > startX):
            dist_sq = (startX - (2 * m - a)) ** 2 + (startY - b) ** 2
            min_dist_sq = min(min_dist_sq, dist_sq)

        # 3. 아래쪽 벽(y = 0) 대칭: (a, -b)
        # 같은 세로선(startX == a)에 있고 목표 공이 내 공보다 아래쪽(b < startY)에 있으면 제외
        if not (startX == a and b < startY):
            dist_sq = (startX - a) ** 2 + (startY - (-b)) ** 2
            min_dist_sq = min(min_dist_sq, dist_sq)

        # 4. 위쪽 벽(y = n) 대칭: (a, 2*n - b)
        # 같은 세로선(startX == a)에 있고 목표 공이 내 공보다 위쪽(b > startY)에 있으면 제외
        if not (startX == a and b > startY):
            dist_sq = (startX - a) ** 2 + (startY - (2 * n - b)) ** 2
            min_dist_sq = min(min_dist_sq, dist_sq)

        answer.append(min_dist_sq)
    
    return answer