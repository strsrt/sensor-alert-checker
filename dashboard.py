import csv

THRESHOLD = 58

with open("sensor_log.csv", newline="", encoding="utf-8") as file:
    records = list(csv.DictReader(file))

records.sort(key=lambda row: row["시간"])
temperatures = [float(row["온도"]) for row in records]

print("온도 상황판")
print(f"전체 기록: {len(records)}건")
print(f"경보 횟수: {sum(t > THRESHOLD for t in temperatures)}회")
print(f"최고 온도: {max(temperatures)}도" if temperatures else "최고 온도: 없음")
print()

for row in records:
    temperature = float(row["온도"])
    bar = "■" * max(0, int(temperature - 45))
    alert = " 경보" if temperature > THRESHOLD else ""
    print(f'{row["시간"]} {row["온도"]}도 {bar}{alert}'.rstrip())

# HTML report (standard library only)
from html import escape
from pathlib import Path

average = f"{sum(temperatures) / len(temperatures):.1f}도" if temperatures else "없음"
peak = max(records, key=lambda row: float(row["온도"])) if records else None
peak_text = f'{escape(peak["온도"])}도 · {escape(peak["시간"])}' if peak else "없음"
alerts = sum(t > THRESHOLD for t in temperatures)
scale = max([1, *(max(0, int(t - 45)) for t in temperatures)])
chart = []
table = []
for row in records:
    t = float(row["온도"])
    time = escape(row["시간"])
    value = escape(row["온도"])
    status = "경보" if t > THRESHOLD else "정상"
    cls = "alert" if t > THRESHOLD else "normal"
    width = max(0, int(t - 45)) / scale * 100
    chart.append(f'<div class="chart-row {cls}"><span>{time}</span><span>{value}도</span><div class="track"><div class="bar" style="width:{width:.2f}%"></div></div><span>{status}</span></div>')
    table.append(f'<tr class="{cls}"><td>{time}</td><td>{value}도</td><td>{status}</td></tr>')

report = f'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>온도 상황판</title>
<style>
:root {{ --primary: #2563eb; --alert: #dc2626; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: #f1f5f9; color: #172033; font-family: system-ui, sans-serif; }}
header {{ background: var(--primary); color: white; padding: 28px; }}
h1 {{ margin: 0; }}
main {{ max-width: 1000px; margin: auto; padding: 24px; }}
.cards {{ display: grid; grid-template-columns: repeat(auto-fit,minmax(180px,1fr)); gap: 16px; }}
.card, section {{ background: white; border-radius: 12px; padding: 20px; border: 1px solid #dbe3ef; }}
.card strong {{ display: block; margin-top: 10px; font-size: 1.4rem; color: var(--primary); }}
section {{ margin-top: 20px; }}
h2 {{ margin-top: 0; }}
.chart-row {{ display: grid; grid-template-columns: 55px 65px minmax(0,1fr) 40px; gap: 8px; align-items: center; margin: 12px 0; font-size: 14px; }}
.track {{ background: #e2e8f0; border-radius: 4px; height: 20px; overflow: hidden; }}
.bar {{ background: var(--primary); height: 100%; }}
.alert .bar {{ background: var(--alert); }}
.alert {{ color: var(--alert); }}
table {{ width: 100%; border-collapse: collapse; text-align: left; }}
th, td {{ padding: 12px; border-bottom: 1px solid #e2e8f0; }}
th {{ color: var(--primary); }}
</style></head><body><header><h1>온도 상황판</h1></header><main>
<div class="cards"><div class="card">기록 수<strong>{len(records)}건</strong></div><div class="card">평균 온도<strong>{average}</strong></div><div class="card">가장 높은 온도와 시간<strong>{peak_text}</strong></div><div class="card">경보 수<strong>{alerts}회</strong></div></div>
<section><h2>시간별 온도 막대 그래프</h2><p>45도 초과 1도당 한 칸 · 58도 초과는 경보</p>{''.join(chart) or '<p>기록 없음</p>'}</section>
<section><h2>전체 기록</h2><table><thead><tr><th>시간</th><th>온도</th><th>상태</th></tr></thead><tbody>{''.join(table)}</tbody></table></section>
</main></body></html>'''
Path(__file__).resolve().with_name("report.html").write_text(report, encoding="utf-8")
