# 양궁 대회
# 프로그래머스 L5 (고급)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/92342
# 알고리즘: 완전탐색, 그리디
# 작성자: 백하은
# 작성일: 2026. 12. 15. 14:51:39

# DFS로 풀었던 문제를 product를 사용해서 풀어본 버전
from itertools import product

def solution(n, info):
    best_diff = 0
    answer = [-1]
    
    # 각 점수를 라이언이 얻는 것(True)과 포기하는 것(False)의 모든 조합 생성
    # 0점은 어차피 점수 차이에 영향을 주지 않으므로 남은 화살을 보관하는 용도로 활용
    for choice in product([True, False], repeat=10):
        ryan = [0] * 11 # 조합마다 맞힌 화살의 개수 기록
        used = 0 # 사용한 화살의 개수
        
        # 해당 점수를 얻기로 한 점수에 화살 배치
        for i in range(10):
            if choice[i]:
                ryan[i] = info[i] + 1
                used += info[i] + 1
        # '이번 조합에서 사용한 화살의 개수 > n'이라면 해당 조합은 실현 불가능하므로 건너뜀
        if used > n:
            continue
        
        # 건너뛰지 않은 조합에서 화살을 모두 쏘고도 남은 화살은 0점에 배치
        ryan[10] = n - used
        
        # 점수 계산
        r_score = 0
        a_score = 0
        for j in range(11):
            if ryan[j] > info[j]:
                r_score += 10 - j
            elif info[j] > 0:
                a_score += 10 - j
        
        diff = r_score - a_score
        
        # 라이언이 우승하지 못하는 경우 -> 건너뛰기
        if diff <= 0:
            continue
            
        # 우선순위에 따른 정답지 찾기
        # - 1순위: 점수 차이가 가장 큰 배열
        # - 2순위(동점일 때): 낮은 점수를 더 많이 맞힌 배열
        if diff > best_diff:
            best_diff = diff
            answer = ryan[:]
        elif diff == best_diff and ryan[::-1] > answer[::-1]:
            answer = ryan[:]
    
    return answer