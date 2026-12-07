# 하노이의 탑
# 프로그래머스 L5 (고급)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/12946
# 알고리즘: 재귀, 분할정복
# 작성자: 백하은
# 작성일: 2026. 12. 07. 14:19:59

"""
[구해야 하는 것]
src번 기둥에 있는 n개의 원판을 dst번 기둥으로 최소 횟수로 옮기는 순서를 [출발 기둥, 도착 기둥] 리스트로 반환
(단, 한 번에 원판 1개씩만 이동 가능)

[변수]
n: 전체 원판 개수
"""

def solution(n):
    answer = []

    # 원판 1개씩만 옮기는 규칙을 지키며, disk_cnt개의 원판을 src -> dst로 옮기는 '일련의 1개씩 이동 과정'을 answer에 기록하는 함수
    def move_disks(disk_cnt, src, temp, dst):
        # 조건: 옮길 원판이 1개 남았을 때만 실제로 원판 1개를 src -> dst로 이동 기록
        if disk_cnt == 1:
            answer.append([src, dst])
            return

        # 1. 가장 큰 원판(disk_cnt번)을 dst로 놓기 위해, 그 위의 (disk_cnt - 1)개를 temp로 치움 -> 이 역시 한 번에 하나씩 옮기는 과정을 재귀 호출에 맡김
        # disk_cnt - 1 != 1이라면 move_disks에 의한 결과는 없이 원판의 개수만 하나 줄어들면서 disk_cnt - 1이 다시 1이 되면 answer에 답이 저장됨
        move_disks(disk_cnt - 1, src, dst, temp)

        # 2. 길이 열렸으므로 가장 큰 원판 1개를 src -> dst로 직접 이동 기록
        answer.append([src, dst])

        # 3. temp에 하나씩 옮겨 쌓아 둔 (disk_cnt - 1)개를 dst의 가장 큰 원판 위로 다시 옮김 -> 이 역시 한 번에 하나씩 옮기는 과정을 재귀 호출에 맡김
        # disk_cnt - 1 != 1이라면 move_disks에 의한 결과는 없이 원판의 개수만 하나 줄어들면서 disk_cnt - 1이 다시 1이 되면 answer에 답이 저장됨
        move_disks(disk_cnt - 1, temp, src, dst)

    # 전체 n개 원판을 1번 기둥(src)에서 3번 기둥(dst)으로 옮기기 시작 (임시 기둥: 2번)
    move_disks(n, 1, 2, 3)

    return answer