# 교점에 별 만들기
# 프로그래머스 L4 (중상)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/87377
# 알고리즘: 수학
# 작성자: 백하은
# 작성일: 2026. 11. 25. 13:25:21

"""
[조건 정리]
1. line에 담겨 있는 원소는 각 리스트 내 원소가 각각 x의 계수, y의 계수, 상수항으로 구성되어 있다. 
ex) [1,2,3]이라면 x + 2y + 3 = 0인 직선이 된다.
2. line에 담긴 여러 직선들의 교점 중 x,y 좌표가 모두 정수인 점에는 *을 찍는다.
3. *이 찍힌 곳을 모두 감싸는 가장 작은 영역의 직사각형을 문자열 리스트로 출력한다.
4. 교점을 구하는 방법
    - 직선 두 개를 골라 연립방정식처럼 풀면 교점 (x, y)가 나온다.
    - 두 직선이 평행하거나 똑같은 직선이면 교점이 없거나 무수히 많으므로 건너뛴다. (문제에서 주어진 교점 공식을 활용한다.)
    - x와 y가 딱 떨어지는 정수일 때만 별을 찍을 좌표로 인정한다.
5. 별을 격자판에 찍는 규칙
    - 정수 교점들의 'x 중 가장 작은 값(min_x)~가장 큰 값(max_x)'과 'y 중 가장 작은 값(min_y)~가장 큰 값(max_y)'을 구한다.
    - 좌표평면은 위로 갈수록 y가 커지지만, 2차원 리스트(격자)는 위쪽이 0번 줄이므로 행(위에서 몇 번째 줄인지)은 max_y - y, 열(왼쪽에서 몇 번째 칸인지)은 x - min_x로 계산한다.
"""

def solution(line):
    # 정수 좌표인 별의 위치 (x, y)를 중복 없이 저장할 집합(set)
    stars = set()
    n = len(line)  # 직선의 총 개수

    # 1단계: 직선 중 두 개를 짝지어 만나는 교점 (x, y) 탐색
    # i번째 직선과 그보다 뒤에 있는 j번째 직선을 짝지어 중복 없이 한 번씩 확인
    for i in range(n):
        a1, b1, c1 = line[i]  # 첫 번째 직선: a1*x + b1*y + c1 = 0
        for j in range(i + 1, n):
            a2, b2, c2 = line[j]  # 두 번째 직선: a2*x + b2*y + c2 = 0

            # 이 값이 0이면 두 직선이 평행하거나 일치한다는 뜻이라 한 점에서 만나지 않으므로 건너뜀
            denom = a1 * b2 - b1 * a2
            if denom == 0:
                continue

            # 실제 교점은 x = x_num / denom, y = y_num / denom
            x_num = b1 * c2 - c1 * b2
            y_num = c1 * a2 - a1 * c2

            # 나눗셈 나머지가 0일 때만 x와 y가 소수가 아닌 '정수'가 됨
            if x_num % denom == 0 and y_num % denom == 0:
                x = x_num // denom  # 정수 x 좌표
                y = y_num // denom  # 정수 y 좌표
                stars.add((x, y))

    # 2단계: 별들을 모두 감싸는 가장 작은 직사각형의 가로·세로 길이를 구함
    min_x = min(pt[0] for pt in stars)
    max_x = max(pt[0] for pt in stars)
    min_y = min(pt[1] for pt in stars)
    max_y = max(pt[1] for pt in stars)

    # 양 끝 좌표를 포함해야 하므로 (큰 값 - 작은 값 + 1)이 사각형의 너비와 높이가 됨
    # 예: x가 1부터 4까지면 1, 2, 3, 4로 총 4개 -> 4 - 1 + 1 = 4
    width = max_x - min_x + 1
    height = max_y - min_y + 1

    # 3단계: 먼저 모든 칸을 '.'으로 채운 빈 격자판(height줄 × width칸)을 만듦
    grid = [['.' for _ in range(width)] for _ in range(height)]

    # 구해둔 별의 좌표 (x, y)를 격자판의 [줄 번호][칸 번호] 위치에 '*'로 바꿈
    for x, y in stars:
        # y좌표가 가장 큰(max_y) 점이 맨 윗줄(0번 줄)에 와야 하므로 max_y에서 y를 뺌
        row = max_y - y
        # x좌표가 가장 작은(min_x) 점이 맨 왼쪽 칸(0번 칸)에 와야 하므로 x에서 min_x를 뺌
        col = x - min_x
        grid[row][col] = '*'

    # 한 줄씩 글자('.', '*')를 이어 붙여 문자열 리스트 형태로 만들어 반환
    return [''.join(r) for r in grid]