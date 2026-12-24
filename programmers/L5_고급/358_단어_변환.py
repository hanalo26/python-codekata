# 단어 변환
# 프로그래머스 L5 (고급)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/43163
# 알고리즘: DFS/BFS
# 작성자: 백하은
# 작성일: 2026. 12. 24. 14:40:53

"""
[단어 변환 규칙]
1. 한 번에 한 개의 알파벳만 바꿀 수 있습니다.
2. words에 있는 단어로만 변환할 수 있습니다. -> 변환할 수 없는 경우에는 0을 return
    (= 알파벳을 하나씩 변환했을 때, 나오는 단어는 word 내에 담겨 있어야 함)
3. begin을 target으로 변환하기 위한 알파벳 변환 횟수 return
"""
from collections import deque

def solution(begin, target, words):
    # 1.target 단어가 words에 포함되어 있는지 확인 -> 없다면 문제의 규칙에서 벗어난 것이므로 0 return
    if target not in words:
        return 0
    
    # 2. 알파벳을 하나씩 바꿔가면서 단어를 바꿀 때, 앞서 사용한 단어는 이후에 사용할 수 없음 -> 사용한 단어는 표시를 해두어야 함
    n = len(words)
    used = [False] * n
    
    # 3. (현재 단어, 알파벳 변환 횟수)를 담은 큐 생성 -> 초기값은 (begin, 0)
    que = deque([(begin,0)])
    
    # 4. 알파벳 변환을 통한 단어 변경 시작
    # 현재단어와 사용하지 않은 word 내 단어의 알파벳을 비교해서 diff_alpha가 1인 단어를 골라 순차적으로 변경하며 진행할 예정
    while que:
        current_word, cnt = que.popleft()
        
        if current_word == target:
            return cnt
        
        else:
            # words에서 단어를 하나씩 꺼내면서 확인
            for i in range(n):
                next_word = words[i]
                
                if not used[i]:
                    diff_alpha = 0
                    
                    # 두 단어의 알파벳을 하나씩 비교
                    for a1, a2 in zip(current_word, next_word):
                        if a1 != a2:
                            diff_alpha += 1
                    
                    # diff_alpha가 1인 단어라면 선택
                    if diff_alpha == 1:
                        used[i] = True
                        que.append((next_word, cnt+1))                
    
    return 0