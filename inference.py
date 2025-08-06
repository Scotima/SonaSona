from TTS.api import TTS
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--text", required=True, help="합성할 문장")
parser.add_argument("--speaker_wav", required=True, help="화자 음성 샘플(.wav) 파일 경로")
parser.add_argument("--out_path", required=True, help="출력할 wav 파일 경로")
parser.add_argument("--language", default="ko", help="언어 코드, 예시: ko")
args = parser.parse_args()

# XTTS 모델 불러오기
tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2")

# 음성 합성
tts.tts_to_file(
    text=args.text,
    speaker_wav=args.speaker_wav,
    language=args.language,
    file_path=args.out_path
)
