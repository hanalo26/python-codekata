# 네트워크
# 프로그래머스 L4 (중상)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/43162
# 알고리즘: DFS/BFS
# 작성자: 백하은
# 작성일: 2026. 12. 03. 15:16:54

"""
# BFS로 푼 방법
from collections import deque

def solution(n, computers):
    # 네트워크의 개수
    answer = 0
    
    # 0번 ~ (n-1)번째 컴퓨터 중 이미 네트워크에 연결된 컴퓨터 목록{이미 네트워크에 연결시킨 컴퓨터는 확인하지 않기 위해서 체크}
    confirmed = [False] * n
    
    # 컴퓨터 번호별로 연결된 네트워크 확인
    # computers의 원소가 [[a, b, 0], [c, d, 1]]이라면, a번째 컴퓨터와 b번째 컴퓨터는 네트워크로 연결되지 않은 것이고 c번째 컴퓨터와 d번째 컴퓨터는 네트워크로 연결된 것이다.
    for i in range(n):
        # 동일한 번호의 컴퓨터는 같은 네트워크에 연결된 것으로 처리
        if not confirmed[i]:
            answer += 1
            confirmed[i] = True
            
            q = deque([i]) # 네트워크에 연결한 컴퓨터 번호 기록
            
            # 큐에 담긴 컴퓨터와 직접 연결된 다른 컴퓨터들을 찾아 같은 네트워크로 묶음
            while q:
                com = q.popleft()
                
                for other_com in range(n):
                    # com번과 other_com번이 직접 연결되어 있고, 아직 다른 네트워크에 포함되지 않은(not confirmed[other_com]) 컴퓨터만 동일한 네트워크에 추가 
                    if computers[com][other_com] == 1 and not confirmed[other_com]:
                        confirmed[other_com] = True
                        q.append(other_com)
    
    return answer"""

# DFS로 푸는 방법
def solution(n, computers):
    # 각 컴퓨터를 이미 어떤 네트워크에 연결했는지 기록 -> 네트워크에 연결된 컴퓨터 여부를 메모해두는 용도
    confirmed = [False] * n 
    
    # 네트워크의 개수
    network_cnt = 0
    
    def dfs(current_com):
        confirmed[current_com] = True
        for next_com in range(n):
            # current_com번째 컴퓨터와 직접 연결되어 있고, 아직 네트워크에 연결하지 않은 컴퓨터라면 이어서 탐색
            if computers[current_com][next_com] == 1 and not confirmed[next_com]:
                dfs(next_com)
                
    #  0번 ~ (n-1)번째 컴퓨터까지 순차적으로 확인
    for com in range(n):
        # 어떤 네트워크에도 연결되지 않은 컴퓨터를 발견하면 dfs함수 적용
        if not confirmed[com]:
            network_cnt += 1
            dfs(com)
            
    return network_cnt        