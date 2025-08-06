import os

# 입력 파일과 출력 파일 경로
input_path = "training_data/metadata.csv"
output_path = "training_data/metadata_fixed.csv"

# 출력 디렉토리 생성 (없을 경우)
os.makedirs(os.path.dirname(output_path), exist_ok=True)

# 변환 시작
with open(input_path, "r", encoding="utf-8") as infile, open(output_path, "w", encoding="utf-8") as outfile:
    for line in infile:
        parts = line.strip().split("|")
        if len(parts) == 3:
            wav, _, text = parts
            outfile.write(f"{wav}|{text}\n")
        else:
            print(f"[WARNING] 형식이 잘못된 줄을 건너뜀: {line.strip()}")

print(f"[INFO] 변환 완료: {output_path}")

