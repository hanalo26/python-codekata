# 양궁 대회
# 프로그래머스 L5 (고급)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/92342
# 알고리즘: 완전탐색, 그리디
# 작성자: 백하은
# 작성일: 2026. 12. 15. 14:36:23

"""
[양궁대회 규칙]
1. 어피치 -> 라이언 순서로 진행
2. 같은 점수를 맞힌 화살이 어피치가 a개이고, 라이언이 b개라면 a>b 또는 a<b라면 둘 중 더 많은 화살을 맞힌 쪽이 해당 점수를 가져감 (단, "a = b ≥ 1이면 어피치, a = b = 0이면 아무도 못 가져감)
3. 최종 점수가 높은 쪽이 우승하지만, 두 선수의 점수가 같다면 우승자는 어피치가 됨

[변수]
n: 화살의 개수
info: 어피치가 맞힌 과녁 점수의 개수를 10점부터 0점까지 순서대로 담은 정수 배열

-> 구해야 하는 것:  라이언이 가장 큰 점수 차이로 우승하기 위해 n발의 화살을 어떤 과녁 점수에 맞혀야 하는지를 10점부터 0점까지 순서대로 담긴 정수 배열 
(단,  라이언이 우승할 수 없는 경우에는 [-1]을 반환)
(단, 방법이 여러가지라면 가장 낮은 점수를 더 많이 맞힌 쪽으로 선택)
"""

def solution(n, info):
    best_diff = 0 # 두 사람의 최대 점수 차이
    answer = [-1]
    ryan = [0] * 11 # 라이언이 점수별 화살을 쏜 기록
    
    # 두 사람의 점수 및 점수차이 계산
    # 이 함수는 solution 함수 내부에 있어서 solution 함수의 변수를 그대로 사용할 수 있음
    def cal_score_diff():
        r_score = 0 # 라이언의 점수
        a_score = 0 # 어피치의 점수
        
        for i in range(11):
            score = 10 - i
            
            # 라이언이 어피치보다 더 많이 맞힌 경우 -> 라이언 득점
            if ryan[i] > info[i]:
                r_score += score
            # 어피치는 라이언이 쏜 화살의 개수 이상으로 쏘고, 1개 이상 맞히면 점수를 얻음
            elif info[i] > 0:
                a_score += score
                
        return r_score - a_score
        
    # 10점부터 0점까지 각 점수를 쏜 화살의 개수를 비교해 해당 점수를 얻을 수 있을지 없을지 비교하는 함수
    # idx는 과녁 위치(0 → 10점, 10 → 0점), num_of_arrorws는 남은 화살 개수를 의미함
    def dfs(idx, num_of_arrorws):
        # 바깥 변수 best_diff, answer에 새 값을 대입하려면 nonlocal 선언이 필요함
        # 💡 그럼 ryan은 왜 nonlocal이 없어도 되는 이유 -> ryan[idx] = ...는 리스트를 새로 대입하는 게 아니라, 기존 리스트의 칸 안의 값만 바꾸는 것이라서
        nonlocal best_diff, answer
        
        # 함수를 종료시키는 조건
        if idx == 10:
            ryan[idx] += num_of_arrorws
            
            # 점수 차이
            diff = cal_score_diff()
            
            # 라이언의 우승 여부 확인
            if diff > 0:
                if diff > best_diff:
                    best_diff = diff
                    answer = ryan[:] # 가장 큰 점수 차이를 만들고, 라이언이 우승하는 경우의 수인 ryan 배열을 복사
                    
                elif diff == best_diff:
                    # 배열을 뒤집어서 0점을 맞힌 화살의 개수부터 차례대로 비교 -> 더 낮은 점수를 많이 맞힌 배열 
                    if ryan[::-1] > answer[::-1]:
                        answer = ryan[:]
            # 다음 탐색을 진행하기 위해 0점에 임시로 옮겨둔 화살을 원상복구함
            ryan[idx] = ryan[idx] - num_of_arrorws
            return
        
        # -- 각 점수별 라이언의 선택에 따른 화살 분배 --
        
        # 옵션 1. 해당 점수 얻기
        need_arrows = info[idx] + 1
        if num_of_arrorws >= need_arrows:
            ryan[idx] = need_arrows
            dfs(idx+1, num_of_arrorws - need_arrows) # 다음 점수로 이동해 dfs 함수 다시 실시
            # 해당 점수를 맞힌 화살의 개수 초기화 (다음 경우의 수 계산을 위해서)
            ryan[idx] = 0
        
        # 옵션 2. 해당 점수 포기 -> 다른 점수에 화살을 맞힐 때 사용
        dfs(idx+1, num_of_arrorws)
        
    # 10점부터 화살 n발을 가지고 라이언이 우승하는 경우의 수 찾기
    # 특정 점수를 얻거나 포기하는 경우의 수를 하나씩 해보면서 정답을 찾음
    # [정답 선택 우선순위]
    # - 1순위: 점수 차이가 가장 큰 배열
    # - 2순위(동점일 때): 낮은 점수를 더 많이 맞힌 배열
    dfs(0, n)
    
    return answer