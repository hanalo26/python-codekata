# 베스트앨범
# 프로그래머스 L4 (중상)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/42579
# 알고리즘: 해시, 정렬
# 작성자: 백하은
# 작성일: 2026. 12. 04. 15:54:45

from collections import defaultdict

def solution(genres, plays):
    # 장르별 총 노래 재생 횟수
    genre_total = defaultdict(int)
    
    # 장르별로 (재생 횟수, 고유 번호)을 담을 리스트 생성
    genre_songs = defaultdict(list)
    
    # idx는 고유번호, genre는 곡의 장르, play는 고유번호idx의 곡이 재생된 횟수
    for idx, (genre, play) in enumerate(zip(genres, plays)):
        genre_total[genre] += play
        genre_songs[genre].append((play, idx))
    
    # genre_total 딕셔너리에서 장르에 따른 총 재생 횟수를 기준으로 내림차순으로 정렬해 장르명만 담아둔 리스트 생성
    sorted_genres = sorted(genre_total.keys(), key=lambda g: genre_total[g], reverse=True)
    
    answer = [] # 베스트 앨범에 들어갈 노래의 고유 번호
    for genre in sorted_genres:   
        # 같은 장르 내에서 가장 많이 재생되었으며, 고유 번호는 낮은 순서대로 정렬
        songs = sorted(genre_songs[genre], key=lambda x: (-x[0], x[1]))
        # 같은 장르 내에서는 재생수가 많고 고유번호가 낮은 최대 2곡까지 수록 가능
        for _, idx in songs[:2]:
            answer.append(idx)
            
    return answer