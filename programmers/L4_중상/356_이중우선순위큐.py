# 이중우선순위큐
# 프로그래머스 L4 (중상)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/42628
# 알고리즘: 힙
# 작성자: 백하은
# 작성일: 2026. 12. 02. 20:26:33

# heap의 성질: 가장 작은 값부터 .heappop()으로 꺼내짐
import heapq

def solution(operations):
    # 최솟값을 저장하는 heap
    min_heap = []
    
    # 최댓값을 저장하는 heap (단, 여기서는 숫자 앞에 -를 붙여서 절댓값으로는 크지만 부호를 적용하면 가장 작은 값이 되어서 나오도록 할 예정)
    max_heap = []
    
    # 해당 위치에 있는 숫자를 지웠는지, 아직 지우지 않았는지 기록해두기 위한 역할 (기본값은 모두 지웠다고 가정)
    # (1) min_heap에서 최솟값을 지웠을때, 같은 위치에 있는 max_heap의 숫자는 이미 지워진 값으로 처리하면 코드의 시간 복잡도를 낮출 수 있음
    # (2) 이러한 처리가 가능한 이유
    # : 힙에서 값을 꺼낼 때는 op 순서대로 각각의 힙에 저장되어 있는데, 힙 내부에서 크기대로 정렬되는 게 아니라 .heappop으로 꺼낼 때 가장 작은 값이 꺼내지는 것이기 때문임
    confirmed = [False]*len(operations)
    
    # operations에 있는 명령어를 하나씩 수행
    for idx, op in enumerate(operations):
        cmd, num_str = op.split() # 띄어쓰기를 기준으로 두 개의 변수로 분리
        num = int(num_str)
        
        # (1) "I 숫자"일때
        if cmd == "I":
            # 같은 숫자(예: 5와 5)가 여러 번 들어올 수 있으므로, "몇 번째로 들어온 숫자인지" 구분하려고 (숫자, idx) 쌍으로 묶어서 넣음
            heapq.heappush(min_heap, (num, idx))
            heapq.heappush(max_heap, (-num, idx))
            
            confirmed[idx] = True
        
        # (2) "D 1"일 때
        elif num == 1:
            # max_heap에 원소가 존재하고, 앞선 명령어에 의해 지워진 원소라면 -> 아직 지워지지 않은 최댓값을 찾을 때까지 계속 삭제
            while max_heap and not confirmed[max_heap[0][1]]:
                heapq.heappop(max_heap)
            # 드디어 앞선 명령어에 의해 지워지지 않은 최댓값을 찾으면, 새로운 최댓값 삭제
            if max_heap:
                _, target_idx_max = heapq.heappop(max_heap)
                confirmed[target_idx_max] = False
        
        # (3) "D -1"일 때
        elif num == -1:
            # min_heap에 원소가 존재하고, 앞선 명령어에 의해 지워진 원소라면 -> 아직 지워지지 않은 최솟값을 찾을 때까지 계속 삭제
            while min_heap and not confirmed[min_heap[0][1]]:
                heapq.heappop(min_heap)
            # 드디어 앞선 명령어에 의해 지워지지 않은 최솟값을 찾으면, 새로운 최솟값 삭제
            if min_heap:
                _, target_idx_min = heapq.heappop(min_heap)
                confirmed[target_idx_min] = False
                
    # 모든 명령을 다 처리했음에도 불구하고, 혹시나 이미 지워져야 하는 숫자가 지워지지 않은 숫자가 있을 수 있으니 heap을 한 번 더 검사함
    while max_heap and not confirmed[max_heap[0][1]]:
                heapq.heappop(max_heap)
    while min_heap and not confirmed[min_heap[0][1]]:
                heapq.heappop(min_heap)
    
    # min_heap과 max_heap 중 하나라도 비어 있다면 [0,0] 반환
    if not min_heap or not max_heap:
        return [0,0]
    
    else:
        max_val = heapq.heappop(max_heap)[0]
        min_val = heapq.heappop(min_heap)[0]
        return [-max_val, min_val]