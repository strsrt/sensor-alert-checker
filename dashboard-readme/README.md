# Sensor Alert Checker | 온도 상황판

센서 기록(`sensor_log.csv`)을 읽어 기준값 58도를 초과한 온도를 확인하고, 터미널 및 오프라인 웹 대시보드로 표시하는 Python 프로그램입니다.

## 실행 방법

Python 3만 필요하며 외부 라이브러리 설치는 필요하지 않습니다.

```bash
python checker.py
python dashboard.py
```

`dashboard.py`를 실행하면 기존 터미널 출력과 함께 같은 폴더에 `report.html`이 생성됩니다. Windows에서는 파일을 두 번 클릭하거나 다음 명령으로 엽니다.

```cmd
start report.html
```

## 실제 실행 화면

![온도 상황판 실제 브라우저 렌더링](docs/dashboard.png)

- 요약 카드: 기록 수, 평균 온도, 최고 온도와 시간, 경보 수
- 시간순 막대 그래프: 45도 초과 1도당 한 칸(소수점 버림), 58도 초과는 빨간색
- 전체 기록 표: 시간, 온도, 상태
- HTML과 CSS가 한 파일에 포함되어 오프라인에서도 표시 가능

## 대표 색 변경

`dashboard.py`의 CSS에서 `--primary: #2563eb;`를 원하는 색으로 바꾸고 다시 실행합니다.

## 데이터 추가 테스트

`sensor_log.csv`의 마지막 줄에 다음 기록을 추가하고 저장합니다.

```csv
18:00,61.5
```

`python dashboard.py`를 다시 실행하고 브라우저를 새로 고칩니다.

![기록 추가 후 실제 브라우저 렌더링](docs/dashboard-updated.png)

| 항목 | 추가 전 | 추가 후 |
| --- | --- | --- |
| 기록 수 | 8건 | 9건 |
| 평균 온도 | 55.5도 | 56.1도 |
| 최고 온도 및 시간 | 60.0도 · 14:00 | 61.5도 · 18:00 |
| 경보 수 | 3회 | 4회 |

확인 후 테스트 기록을 되돌립니다. 기존 미커밋 변경 사항이 없는지 먼저 확인하세요.

```bash
git restore sensor_log.csv
python dashboard.py
```

## 검증 환경

저장소 브랜치의 Python 및 CSV 파일과 Git blob 해시가 일치하는 복사본을 실제 실행했습니다. 생성된 HTML을 Chromium에서 렌더링하여 위 화면을 캡처했습니다. 테스트용 CSV는 원본으로 복원했습니다.

이 저장소는 실습용으로 fork한 저장소입니다.
