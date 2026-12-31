# 여행경로
# 프로그래머스 L5 (고급)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/43164
# 알고리즘: DFS, 그래프
# 작성자: 백하은
# 작성일: 2026. 12. 31. 15:28:35

"""
[출발지] ICN 공항
[목표] ICN 공항에서 출발해 주어진 모든 항공권을 다 사용했을때, 방문하게 되는 공항 이름을 리스트로 return
[제한]
- 모든 항공권을 사용하는 코스가 여러 개라면, 알파벳 순서가 앞서는 코스를 return할 것 
  (예: ["ICN","ATL",...]이 ["ICN","SFO",...]보다 앞섬)

* tickets = [출발지, 도착지]
"""
from collections import defaultdict

def solution(tickets):
    # airport[a]: a에서 이동할 수 있는 공항 목록
    # 리스트에 값을 넣을 때, 알파벳 기준으로 내림차순으로 넣으면 .pop()을 썼을 때는 알파벳 기준 오름차순으로 꺼낼 수 있음
    airport = defaultdict(list)
    for a, b in sorted(tickets, reverse=True):
        airport[a].append(b)
    
    # 이동 중인 경로(현재 위치)
    stack = ["ICN"]
    
    # 확정된 이동 경로
    route = []
    
    while stack:
        # 현재 위치
        top = stack[-1]
        if airport[top]:
            # 이동할 수 있는 공항이 있다면, 알파벳 기준으로 가장 빠른 공항으로 이동
            stack.append(airport[top].pop())
        else:
            # 이동할 수 있는 공항이 없다면, 최종 도착지부터 순차적으로 이동경로 확정
            route.append(stack.pop())
    
    # 최종 도착지부터 하나씩 쌓았으므로, 최종 이동경로는 route를 뒤집은 것과 같음
    return route[::-1]