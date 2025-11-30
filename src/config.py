import os
from dotenv import load_dotenv

# .env 파일 로드
load_dotenv() 

# AWS 및 설정 정보 정의 (환경 변수에서 가져옴)
AWS_ACCESS_KEY = os.environ.get('AWS_ACCESS_KEY')
AWS_SECRET_KEY = os.environ.get('AWS_SECRET_KEY')
BUCKET_NAME = os.environ.get('BUCKET_NAME')
REGION = os.environ.get('REGION')

# 데이터 저장 경로 설정
RAW_FOLDER = os.environ.get('RAW_FOLDER')
PROCESSED_FOLDER = os.environ.get('PROCESSED_FOLDER')