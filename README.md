# 네이버 뉴스 크롤러

네이버 뉴스 검색 결과에서 뉴스 기사의 제목과 링크를 자동으로 수집하는 Python 크롤링 프로그램입니다.

## 📋 목차

- [주요 기능](#주요-기능)
- [시작하기](#시작하기)
  - [요구사항](#요구사항)
  - [설치 방법](#설치-방법)
- [사용 방법](#사용-방법)
- [결과 파일](#결과-파일)
- [코드 설명](#코드-설명)
- [문제 해결](#문제-해결)
- [변경사항](#변경사항)

## ✨ 주요 기능

- 🔍 **키워드 검색**: 원하는 키워드로 네이버 뉴스 검색
- 📅 **날짜 필터링**: 어제 날짜 기준 뉴스만 자동 검색
- 📜 **자동 스크롤**: 페이지 하단까지 자동 스크롤하여 모든 콘텐츠 수집
- 📊 **데이터 추출**: 뉴스 제목과 링크를 자동으로 추출
- 💾 **CSV 저장**: 수집된 데이터를 CSV 파일로 자동 저장
- 🎯 **대량 수집**: 스크롤을 통해 보이지 않는 콘텐츠까지 수집 (131개 이상)

## 🚀 시작하기

### 요구사항

- Python 3.7 이상
- Chrome 브라우저 (자동으로 ChromeDriver 다운로드)
- 인터넷 연결

### 설치 방법

1. **프로젝트 다운로드**
   ```bash
   git clone <repository-url>
   cd naverNews
   ```

2. **의존성 패키지 설치**
   ```bash
   pip install -r requirements.txt
   ```

   또는 개별 설치:
   ```bash
   pip install selenium webdriver-manager pandas
   ```

3. **설치 확인**
   ```bash
   python crawlingTest.py
   ```

## 📖 사용 방법

### 기본 사용법

1. **프로그램 실행**
   ```bash
   python crawlingTest.py
   ```

2. **실행 결과**
   - 콘솔에 진행 상황과 결과가 표시됩니다
   - `results/` 디렉토리에 CSV 파일이 자동으로 저장됩니다

### 키워드 변경하기

코드에서 키워드를 변경하려면 `crawlingTest.py` 파일의 13번째 줄을 수정하세요:

```python
keyword = '[포토]'  # 원하는 키워드로 변경
```

예시:
```python
keyword = '비트코인'    # 비트코인 뉴스 검색
keyword = '코스피'      # 코스피 뉴스 검색
keyword = 'K-POP'      # K-POP 뉴스 검색
```

### 날짜 변경하기

기본적으로 어제 날짜를 자동으로 사용합니다. 다른 날짜를 사용하려면 `crawlingTest.py` 파일을 수정하세요:

```python
# 현재: 어제 날짜 자동 계산
yesterday = datetime.now() - timedelta(days=1)
date_str = yesterday.strftime('%Y%m%d')

# 특정 날짜 사용 예시
# date_str = '20260115'  # 2026년 1월 15일
```

## 📁 결과 파일

### 파일 위치

```
naverNews/
└── results/
    └── {날짜}_newsCrawling.csv
```

예시: `results/20260116_newsCrawling.csv`

### 파일 형식

CSV 파일은 다음 컬럼을 포함합니다:

| 기사 제목 | 뉴스 링크 |
|---------|----------|
| [포토] 트럼프와 마차도 | https://www.news1.kr/photos/7700955 |
| [포토]코스피 사상 처음으로 4,800대 | http://www.edaily.co.kr/news/... |

### 파일 사용

- **Excel에서 열기**: Excel 또는 Google Sheets에서 직접 열 수 있습니다
- **Pandas로 읽기**: 
  ```python
  import pandas as pd
  df = pd.read_csv('results/20260116_newsCrawling.csv')
  print(df)
  ```

## 💻 코드 설명

### 주요 코드 구조

```python
# 1. 키워드 및 날짜 설정
keyword = '[포토]'
yesterday = datetime.now() - timedelta(days=1)
date_str = yesterday.strftime('%Y%m%d')

# 2. URL 생성
url = f'https://search.naver.com/search.naver?where=news&query={keyword}&pd=3&ds={date_str}&de={date_str}'

# 3. Selenium 웹드라이버 설정
driver = webdriver.Chrome(service=service, options=chrome_options)

# 4. 페이지 접속 및 스크롤
driver.get(url)
# 자동 스크롤 수행 (최대 5번)

# 5. 뉴스 데이터 추출
articles = driver.find_elements(By.CSS_SELECTOR, 'a[data-heatmap-target=".tit"]')
for element in articles:
    link = element.get_attribute('href')
    title = element.find_element(By.CSS_SELECTOR, 'span.sds-comps-text').text

# 6. CSV 파일로 저장
df = pd.DataFrame(news_data)
df.to_csv(csv_filepath, index=False, encoding='utf-8-sig')
```

### 주요 함수 및 기능

#### 1. 자동 스크롤 기능
- 페이지 하단까지 자동 스크롤
- 새로운 콘텐츠 로드 여부 확인
- 최대 5번 반복하여 모든 콘텐츠 수집

#### 2. 데이터 추출
- CSS 셀렉터: `a[data-heatmap-target=".tit"]`
- 제목 추출: `span.sds-comps-text` 또는 요소의 텍스트
- 링크 추출: `get_attribute('href')`

#### 3. CSV 저장
- 파일명: `{날짜}_newsCrawling.csv`
- 인코딩: UTF-8 (BOM 포함)로 한글 처리
- 저장 위치: `results/` 디렉토리

## 🔧 문제 해결

### 문제 1: ChromeDriver 오류

**증상**: `WebDriverException` 또는 ChromeDriver 관련 오류

**해결 방법**:
- `webdriver-manager`가 자동으로 ChromeDriver를 다운로드합니다
- Chrome 브라우저가 설치되어 있어야 합니다
- 네트워크 연결을 확인하세요

### 문제 2: 기사가 수집되지 않음

**증상**: "기사를 찾을 수 없습니다" 또는 0개 수집

**가능한 원인**:
- 네이버 뉴스 페이지 구조 변경
- 네트워크 연결 문제
- 검색 키워드에 해당하는 뉴스가 없음

**해결 방법**:
- 인터넷 연결 확인
- 다른 키워드로 테스트
- `headless` 모드를 `False`로 변경하여 브라우저에서 직접 확인:
  ```python
  chrome_options.add_argument('--headless')  # 이 줄을 주석 처리
  ```

### 문제 3: 한글이 깨져서 저장됨

**증상**: CSV 파일에서 한글이 깨짐

**해결 방법**:
- 코드에서 이미 `encoding='utf-8-sig'`를 사용하고 있습니다
- Excel에서 열 때 UTF-8 인코딩으로 열어주세요
- Google Sheets는 자동으로 올바르게 인식합니다

### 문제 4: 스크롤이 너무 오래 걸림

**증상**: 프로그램 실행 시간이 너무 길어짐

**해결 방법**:
- `max_scrolls` 값을 줄이세요 (기본값: 5)
- `scroll_pause_time` 값을 줄이세요 (기본값: 2초)

## 📝 주의사항

1. **웹 크롤링 윤리**
   - 네이버의 robots.txt를 확인하세요
   - 과도한 요청은 피하세요
   - 개인적인 용도로만 사용하세요

2. **데이터 사용**
   - 수집된 데이터는 개인적인 용도로만 사용하세요
   - 저작권을 존중하세요
   - 상업적 이용 시 법적 책임을 확인하세요

3. **성능**
   - 스크롤로 인해 실행 시간이 소요될 수 있습니다 (약 30초~1분)
   - 대량의 데이터 수집 시 네트워크 사용량을 고려하세요

## 🛠️ 커스터마이징

### 스크롤 횟수 변경

```python
max_scrolls = 5  # 원하는 횟수로 변경 (더 많이 수집하려면 증가)
```

### 표시할 결과 개수 변경

```python
display_count = min(50, len(title_tot))  # 50을 원하는 숫자로 변경
```

### Headless 모드 해제 (브라우저 창 보기)

```python
# chrome_options.add_argument('--headless')  # 이 줄을 주석 처리
```

## 📞 문의 및 지원

문제가 발생하거나 질문이 있으시면 이슈를 등록해주세요.

## 📝 변경사항

### Version 1.1.0 (2026-01-17)

#### 변경사항
- **키워드 변경**: 기본 검색 키워드를 `[포토]`에서 `패션`으로 변경
- **URL 옵션 추가**: 검색 URL에 `photo=1` 파라미터 추가
  - 포토 관련 뉴스 필터링 옵션 활성화

#### 영향
- 패션 관련 뉴스 검색에 최적화
- 포토 옵션으로 이미지가 포함된 뉴스 우선 검색

---

### Version 1.0.0 (2026-01-17)

#### 초기 릴리스
- 네이버 뉴스 크롤러 기본 기능 구현
- 키워드 검색 기능 (`[포토]` 키워드)
- 어제 날짜 자동 필터링
- 자동 스크롤 기능으로 대량 데이터 수집
- 뉴스 제목 및 링크 추출
- CSV 파일 자동 저장
- Selenium 기반 동적 콘텐츠 크롤링
- results 디렉토리 자동 생성
- README.md 문서화

---

## 📄 라이선스

이 프로젝트는 개인 학습 및 연구 목적으로 제공됩니다.

---

**Happy Crawling! 🚀**
