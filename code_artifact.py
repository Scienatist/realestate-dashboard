import json
from datetime import datetime

# 1. 파이썬에서 크롤링이나 API로 가져온 새로운 데이터라고 가정합니다.
# 실제로는 국토부 API, 네이버 부동산 등을 긁어와 Pandas로 처리한 뒤 이 리스트를 만듭니다.
new_real_estate_data = [
    { "name": "과천시 푸르지오써밋", "lat": 37.4294, "lng": 126.9875, "sale": 182000, "jeonse": 92000, "reg": "투기과열지구", "desc": "과천 대장주, 가격 소폭 상승" },
    { "name": "성남 분당구 파크뷰", "lat": 37.3639, "lng": 127.1069, "sale": 154000, "jeonse": 85000, "reg": "비규제", "desc": "안정적인 흐름 유지중" },
    { "name": "용인 수지구 롯데캐슬", "lat": 37.3135, "lng": 127.0805, "sale": 110000, "jeonse": 68000, "reg": "비규제", "desc": "전세가율 상승세 (갭투자 매력도 증가)" },
    { "name": "수원 광교 자연앤힐스테이트", "lat": 37.2882, "lng": 127.0535, "sale": 147000, "jeonse": 75000, "reg": "비규제", "desc": "호수공원 접근성" },
    { "name": "화성 동탄역 롯데캐슬", "lat": 37.1995, "lng": 127.0945, "sale": 165000, "jeonse": 65000, "reg": "비규제", "desc": "GTX 호재로 인한 지속적 매수세" }
]

def update_html(html_path):
    # 오늘 날짜
    today_str = datetime.now().strftime("%Y-%m-%d")
    
    # 데이터를 JSON 문자열로 변환
    data_json_str = json.dumps(new_real_estate_data, ensure_ascii=False, indent=4)
    
    # 기존 HTML 읽기
    with open(html_path, 'r', encoding='utf-8') as file:
        content = file.read()
        
    # HTML 내에서 교체할 부분 찾기 (간단한 문자열 치환 활용)
    # 1. DATA_PAYLOAD 업데이트
    start_marker = "const DATA_PAYLOAD = "
    end_marker = "];\n"
    
    start_idx = content.find(start_marker)
    if start_idx != -1:
        end_idx = content.find(end_marker, start_idx) + len(end_marker)
        old_data_section = content[start_idx:end_idx]
        new_data_section = f"const DATA_PAYLOAD = {data_json_str};\n"
        content = content.replace(old_data_section, new_data_section)
        
    # 2. UPDATE_DATE 업데이트
    date_marker_start = 'const UPDATE_DATE = "'
    date_marker_end = '";'
    
    d_start_idx = content.find(date_marker_start)
    if d_start_idx != -1:
        d_end_idx = content.find(date_marker_end, d_start_idx) + len(date_marker_end)
        old_date_section = content[d_start_idx:d_end_idx]
        new_date_section = f'const UPDATE_DATE = "{today_str}";'
        content = content.replace(old_date_section, new_date_section)

    # 새로운 내용으로 덮어쓰기
    with open(html_path, 'w', encoding='utf-8') as file:
        file.write(content)
        
    print(f"✅ 대시보드가 성공적으로 업데이트 되었습니다. (기준일: {today_str})")

if __name__ == "__main__":
    # index.html 파일이 같은 폴더에 있다고 가정합니다.
    update_html('index.html')