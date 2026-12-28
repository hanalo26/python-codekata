# 가장 먼 노드
# 프로그래머스 L5 (고급)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/49189
# 알고리즘: 그래프, BFS
# 작성자: 백하은
# 작성일: 2026. 12. 28. 15:54:28

"""
[조건]
- 간선은 양방향으로 설치되어 a->b 또는 b->a 이동이 모두 가능함
- 1번 노드로부터 가장 멀리 떨어진 노드의 개수 구하기
- 1번 노드에서 i번 노드로 이동하는 거리(=간선의 개수)가 최단거리로 이동했을 때의 값이 가장 큰 것 = 가장 멀리 떨어진 노드
"""
from collections import deque

def solution(n, edge):
    # 그래프 그리기
    """
    i번째 노드와 연결된 노드를 아래와 같이 기록할 예정
    graph = [
        [],    # 0번 노드 (사용하지 않음)
        [a,b], # 1번 노드와 연결된 노드
        [c,d]  # 2번 노드와 연결된 노드
    ]
    ㄴ 바깥쪽 리스트의 인덱스가 노드 번호를 의미하고, 내부 리스트에 그 노드와 연결된 노드 번호 정보를 담아둠
    """
    graph = [[] for _ in range(n+1)]
    for a, b in edge:
        graph[a].append(b)
        graph[b].append(a)
    
    # 1번 노드를 기준으로 i번 노드까지의 최단 거리 구하기 (-1은 아직 방문하지 않았다는 의미)
    dist = [-1] * (n+1)
    dist[1] = 0    # 1번 노드에서 1번 노드로 이동하는 최단거리 = 0
    q = deque([1]) # 방문할 노드를 담는 큐 (1번 노드에서 시작)
    
    while q:
        cur = q.popleft()
        for nxt in graph[cur]:
            # 처음 방문한 노드라면?
            if dist[nxt] == -1:
                # 거리 +1
                dist[nxt] = dist[cur]+1
                q.append(nxt)
    
    # 최단 거리로 이동했을 때의 이동 거리를 기록한 값 중에 가장 큰 값을 가진 노드의 개수 count
    max_dist_value = max(dist)
    return dist.count(max_dist_value)