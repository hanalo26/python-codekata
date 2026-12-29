# 섬 연결하기
# 프로그래머스 L5 (고급)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/42861
# 알고리즘: 그래프, MST
# 작성자: 백하은
# 작성일: 2026. 12. 29. 13:04:14

"""
[섬을 연결하는 조건]
1. 섬은 1~100개 존재함
2. 섬의 번호는 0번부터 n-1번까지 존재함
3. costs: [섬a, 섬b, 다리 건설 비용]
4. 다른 섬을 거쳐서 연결된 섬도 서로 연결되었다고 판단함

[출력해야 하는 것] 모든 섬을 연결하기 위한 최소 비용

[섬을 연결하는 알고리즘]
1. 다리 건설 비용이 저렴한 순서대로 costs 정렬
2. 건설 비용이 저렴한 다리부터 하나씩 check하면서 두 섬이 다른 섬을 거쳐서도 연결되지 않은 경우에만 다리를 건설함
3. 두 섬의 연결여부도 함께 체크하면서 가야 함 -> SQL 코드카타에서 자주 풀던 root-parent 구조로 풀어갈 예정
"""

def solution(n, costs):
    # parent[i]: i번 섬의 바로 직전 섬의 번호 (처음엔 자기 자신) -> parent를 따라 거슬러 올라가며 한 그룹당 하나의 섬을 대표로 삼음 -> 그 섬과 연결되어 있다면 다른 섬을 거쳐서라도 또 다른 섬들과 연결되기 때문에
    parent = list(range(n))
    
    # x번 섬이 속한 그룹의 대표 섬을 찾는 함수
    def find(x):
        while parent[x] != x:
            # 한 단계 위를 건너뛰도록 연결 → 다음 탐색이 빨라짐
            parent[x] = parent[parent[x]] 
            x = parent[x]
        return x
    
    # 다리 건설 비용
    total_cost = 0
    # 설치한 다리의 개수
    bridge_cnt = 0
    
    # 건설 비용이 저렴한 다리부터 확인
    for a, b, cost in sorted(costs, key=lambda x: x[2]):
        root_a = find(a)
        root_b = find(b)
        
        # 이미 같은 그룹이라면? -> 이미 설치된 다른 다리로 이동 가능
        if root_a == root_b:
            continue
        
        # 같은 그룹이 아니라면 -> 두 섬을 연결하는 다리를 건설하고, 이제부터 두 섬이 속한 그룹의 섬들은 서로 왕래 가능
        else:
            parent[root_b] = root_a
            total_cost += cost
            bridge_cnt += 1
        
        # 섬 n개를 모두 연결하기 위한 다리 개수는 n-1
        if bridge_cnt == n-1:
            break
    
    return total_cost