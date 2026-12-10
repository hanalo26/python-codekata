# 조이스틱
# 프로그래머스 L5 (고급)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/42860
# 알고리즘: 그리디
# 작성자: 백하은
# 작성일: 2026. 12. 10. 16:57:36

def solution(name):
    # 1.단어의 길이
    n = len(name)
    
    # 2. 알파벳을 바꾸는 조작(상하)
    up_down = 0
    
    for c in name:
        # a->b->c의 순서로 움직일 때, a를 기준으로 몇 번 움직여야 하는지 계산
        up = ord(c) - ord("A")
        # 알파벳 역순으로 움직일 때, 움직여야 하는 횟수 (알파벳은 26개)
        down = 26 - up
        # a를 기준으로 조이스틱을 더 적게 움직일 수 있는 방향과 그 횟수
        up_down += min(up, down)
    
    # 3. 커서의 위치를 바꾸는 조작(좌우)
    move = n-1 #거꾸로 가는 조작은 하지 않다고 가정함(초기값)
    
    # A가 연속된 구간 중 어디서 잘라야 최선인지는 미리 알 수 없으므로 전부 시도
    for i in range(n):
        # i번째 글자 바로 뒤에 이어지는 A는 건너뛸 것이며, j는 그 과정에서 처음으로 만난 A가 아닌 글자의 위치
        j = i+1 #다음 글자부터 A인지 확인하기 위한 초기값 설정
        while j < n and name[j] == "A":
            j += 1
            
        # 왼쪽으로 이동했을 때와 오른쪽으로 이동했을 때의 이동횟수 비교
        right = i
        left = n - j
        
        # 'right*2+left'의 의미: 오른쪽으로 갔다가 되돌아와서 반대쪽으로 이동하는 경로의 이동 횟수 (0 -> i -> 0 -> j로 이동하는 경우)
        # 'left*2+right'의 의미: 왼쪽으로 갔다가 되돌아와서 오른쪽으로 이동하는 경로 (0 -> j -> 0 -> i)
        # -> 이걸 계산하는 이유는 어차피 다녀올거라면 짧은 쪽을 먼저 다녀오는 것이 이득이라서
        move = min(move, right*2+left, left*2+right)
    
    # 답
    answer = up_down + move
    
    return answer