from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
from datetime import datetime, timedelta
import time
import os

# 키워드, URL
keyword = '패션'

# 어제 날짜 계산 (YYYYMMDD 형식)
yesterday = datetime.now() - timedelta(days=1)
date_str = yesterday.strftime('%Y%m%d')

# 날짜 필터가 포함된 URL 생성 (photo=1 옵션 추가)
url = f'https://search.naver.com/search.naver?where=news&query={keyword}&pd=3&ds={date_str}&de={date_str}&photo=1'

# results 디렉토리 생성
results_dir = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(results_dir, exist_ok=True)

print(f"검색 키워드: {keyword}")
print(f"검색 날짜: {date_str} (어제 하루)")

# Chrome 웹드라이버 설정
chrome_options = Options()
chrome_options.add_argument('--headless')  # 백그라운드 실행
chrome_options.add_argument('--no-sandbox')
chrome_options.add_argument('--disable-dev-shm-usage')
chrome_options.add_argument('--disable-gpu')
chrome_options.add_argument('--window-size=1920,1080')
chrome_options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=chrome_options)

print("\n[정보] 웹드라이버 시작...")

try:
    # 페이지 접속
    driver.get(url)
    time.sleep(3)  # 페이지 로딩 대기
    
    # 스크롤하여 동적 콘텐츠 로드 유도
    print("[정보] 스크롤하여 추가 콘텐츠 로딩 중...")
    
    # 페이지 하단까지 스크롤
    last_height = driver.execute_script("return document.body.scrollHeight")
    
    # 여러 번 스크롤하여 모든 콘텐츠 로드
    scroll_pause_time = 2
    scroll_count = 0
    max_scrolls = 5  # 최대 5번 스크롤
    
    while scroll_count < max_scrolls:
        # 페이지 하단으로 스크롤
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(scroll_pause_time)
        
        # 새로운 콘텐츠 로드 확인
        new_height = driver.execute_script("return document.body.scrollHeight")
        if new_height == last_height:
            # 더 이상 새로운 콘텐츠가 없으면 종료
            break
        last_height = new_height
        scroll_count += 1
        
        # 중간 지점으로도 스크롤하여 모든 요소 활성화
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight/2);")
        time.sleep(scroll_pause_time)
    
    print(f"[정보] 스크롤 완료 ({scroll_count}번 수행)")
    
    # 뉴스 제목 포함 부분 필터링
    wait = WebDriverWait(driver, 10)
    articles = driver.find_elements(By.CSS_SELECTOR, 'a[data-heatmap-target=".tit"]')
    print(f"찾은 기사 수: {len(articles)}개")

    # 뉴스 제목과 링크 추출
    news_data = []
    for element in articles:
        # 링크 추출
        link = element.get_attribute('href')
        
        # 제목 추출 (내부 span 태그에서 추출 시도)
        try:
            title = element.find_element(By.CSS_SELECTOR, 'span.sds-comps-text').text
        except:
            # span 태그가 없으면 요소 자체의 텍스트 사용
            title = element.text
        
        if title and link:
            news_data.append({
                "기사 제목": title,
                "뉴스 링크": link
            })

    # 첫 번째 기사 확인
    if news_data:
        print(f"\n첫 번째 기사 제목: {news_data[0]['기사 제목']}")
        print(f"첫 번째 기사 링크: {news_data[0]['뉴스 링크']}")
    else:
        print("\n기사를 찾을 수 없습니다.")

    # 뉴스 데이터프레임 생성
    if news_data:
        title_tot = pd.DataFrame(news_data)
        print(f"\n[수집 결과 요약]")
        print(f"총 {len(title_tot)}개의 뉴스 수집 (제목 + 링크)")
        
        # 상위 50개 출력 (수집된 기사가 50개 미만이면 전체 출력)
        display_count = min(50, len(title_tot))
        print(f"\n[상위 {display_count}개 결과]")
        print(title_tot.head(display_count))
        
        # 50개보다 많으면 전체 개수 안내
        if len(title_tot) > 50:
            print(f"\n참고: 총 {len(title_tot)}개의 기사 중 상위 {display_count}개만 표시했습니다.")
        
        # CSV 파일로 저장
        csv_filename = f"{date_str}_newsCrawling.csv"
        csv_filepath = os.path.join(results_dir, csv_filename)
        title_tot.to_csv(csv_filepath, index=False, encoding='utf-8-sig')
        print(f"\n[정보] 결과가 CSV 파일로 저장되었습니다: {csv_filepath}")
    else:
        print("\n데이터프레임을 생성할 수 없습니다. 기사가 없습니다.")

finally:
    # 웹드라이버 종료
    driver.quit()
    print("\n[정보] 웹드라이버 종료 완료")