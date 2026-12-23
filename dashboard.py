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
