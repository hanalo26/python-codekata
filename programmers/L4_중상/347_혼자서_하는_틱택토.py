# 혼자서 하는 틱택토
# 프로그래머스 L4 (중상)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/160585
# 알고리즘: 시뮬레이션
# 작성자: 백하은
# 작성일: 2026. 11. 23. 15:29:46

"""
[구하고자 하는 것]
- 주어진 3x3 게임판(board)이 틱택토 규칙을 지켜서 나올 수 있는 상황이면 1, 아니면 0을 반환 

[게임 규칙]
1. 선공 'O', 후공 'X'가 번갈아 진행
-> O의 개수는 X의 개수와 같거나 X의 개수보다 하나 많아야 함

2. 가로, 세로, 대각선 중 하나에 같은 표식이 연달아 3개 나와야 함
-> 'O'가 승리했다면, 'O'가 마지막으로 두고 끝난 것이므로 반드시 "(O의 개수) == (X의 개수) + 1"
-> 'X'가 승리했다면, 'X'가 마지막으로 두고 끝난 것이므로 반드시 "(O의 개수) == (X의 개수)"

3. 반드시 승자는 1명
"""
# 가로,세로,대각선을 검사하는 함수
def has_win(board, player):
    # 가로, 세로, 대각선 중 하나에 같은 표식이 연달아 3개 나오는지 검사하는 함수
    rows = len(board)
    cols = len(board[0])
    
    # 1. 가로
    for r in range(rows):
        is_wide_win = True
        for c in range(cols):
            # r행에 있는 모든 c열에 대해 검사
            if board[r][c] != player:
                is_wide_win = False
                break
        if is_wide_win:
            return True
    
    # 2. 세로
    for c in range(cols):
        is_heigh_win = True
        for r in range(rows):
            # c열에 있는 모든 r행에 대해 검사
            if board[r][c] != player:
                is_heigh_win = False
                break
        if is_heigh_win:
            return True
    
    # 3. 대각선(좌상단 -> 우하단)
    is_diangle1_win = True
    for i in range(rows):
        if board[i][i] != player:
            is_diangle1_win = False
            break
    if is_diangle1_win:
        return True
    
    # 4. 대각선(우상단 -> 좌하단)
    is_diangle2_win = True
    for j in range(rows):
        # (!수정!) board[0][2], board[1][1], board[2][0]을 조사해야 하는데, [j][j]로 쓰면 버그가 생길 수 있음
        if board[j][rows-1-j] != player:
            is_diangle2_win = False
            break
    if is_diangle2_win:
        return True
    
    # 승리 조건을 모두 만족하지 않을 때
    return False

# Main
def solution(board):
    # 1. 'O'와 'X'의 개수
    o_cnt = sum(r1.count('O') for r1 in board)
    x_cnt = sum(r2.count('X') for r2 in board)
    
    # 2. 플레이 순서에 따른 ('O'와 'X'의 개수)의 규칙을 만족하지 않으면 실현 불가능
    if not (o_cnt == x_cnt or o_cnt == x_cnt + 1):
        return 0
    
    # 3. 승리 여부 확인
    o_win = has_win(board, 'O')
    x_win = has_win(board, 'X')
    
    # 4. 둘 다 승리로 취급되는 경우 -> 실현 불가능
    if o_win and x_win:
        return 0
    
    # 5. 승리자에 따른 마커 개수 조건이 만족하는지 확인 -> 만족하지 않으면 실현 불가능
    if o_win and o_cnt != x_cnt + 1:
        return 0
    
    if x_win and o_cnt != x_cnt:
        return 0
    
    # 위 조건을 모두 통과해야 실현 가능한 상황
    return 1