# 이모티콘 할인행사
# 프로그래머스 L5 (고급)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/150368
# 알고리즘: 완전탐색
# 작성자: 백하은
# 작성일: 2026. 12. 14. 15:33:32

"""
(1) users : 사용자 n명의 구매 기준 [구매 기준 할인율, 이모티콘 플러스로 바꾸는 기준 금액]
(2) emoticons : 이모티콘 m개의 정가 [이모티콘별 정가]
(3) 할인율은 10, 20, 30, 40%로만 적용 가능
(4) 이번 행사의 목표 (우선순위 있음)
    - 1순위: 이모티콘 플러스 가입자 수 최대
    - 2순위: 가입자 수가 같다면 판매액 최대
(5) 출력해야 하는 것 = [이모티콘 플러스 가입자 수, 이모티콘 매출액]
"""
from itertools import product

def solution(users, emoticons):
    answer = [0,0] # [이모티콘 플러스 가입자 수, 이모티콘 매출액]
    
    # 할인율(%)
    discount_rates = [10, 20, 30, 40]
    
    # 이모티콘의 개수만큼 할인율을 중복 적용해 만든 이모티콘 할인가 확인
    num_of_emoji = len(emoticons)
    
    # 각 이모티콘이 얼마나 할인하고 있는지에 대한 시나리오를 씀 (ex) [10,10] -> 0번 이모티콘과 1번 이모티콘은 모두 10% 할인 중!
    for rates in product(discount_rates, repeat=num_of_emoji):
        num_of_plus_users = 0 # 이모티콘 플러스 가입자 수
        total_sales = 0 # 이모티콘 매출액
        
        for min_rate, limit in users:
            used_money = 0
            for price, rate in zip(emoticons, rates):
                # 기준 할인율 이상이면 할인가로 구매(그렇지 않으면 구매x)
                if rate >= min_rate:
                    used_money += price * (100-rate) // 100
            
            # 이모티콘 플러스로 넘어가야 하는 조건인지 확인
            # 기준 금액 이상 → 구매를 취소하고 플러스 가입자가 됨
            # 기준 금액 미만 → 구매액이 매출로 들어감
            if used_money >= limit:
                num_of_plus_users += 1
            else:
                total_sales += used_money
                
        # 가입자 수, 매출액 기준으로 비교
        answer = max(answer, [num_of_plus_users, total_sales])
    
    return answer