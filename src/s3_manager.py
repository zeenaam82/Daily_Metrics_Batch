import boto3
from io import StringIO
import os
from .config import AWS_ACCESS_KEY, AWS_SECRET_KEY, BUCKET_NAME, REGION

# S3 클라이언트 초기화
s3_client = boto3.client(
    's3',
    aws_access_key_id=AWS_ACCESS_KEY,
    aws_secret_access_key=AWS_SECRET_KEY,
    region_name=REGION
)

def upload_file_to_s3(local_file_path: str, s3_folder: str) -> str:
    """ 로컬 파일을 S3에 업로드 """
    try:
        s3_key = f"{s3_folder}/{os.path.basename(local_file_path)}"
        s3_client.upload_file(local_file_path, BUCKET_NAME, s3_key)
        print(f"[S3 Upload] {local_file_path} -> s3://{BUCKET_NAME}/{s3_key}")
        return s3_key
    except Exception as e:
        print(f"[Error] 업로드 실패: {e}")
        return ""

def read_data_from_s3(s3_key: str):
    """ S3에서 데이터를 읽어와서 Body 객체 반환 """
    try:
        obj = s3_client.get_object(Bucket=BUCKET_NAME, Key=s3_key)
        print(f"[S3 Read] {s3_key} 읽기 성공")
        return obj['Body']
    except Exception as e:
        print(f"[Error] S3 읽기 실패: {e}")
        return None

def save_dataframe_to_s3(df, s3_key: str):
    """ Pandas DataFrame을 S3에 CSV 형태로 직접 저장 """
    try:
        csv_buffer = StringIO()
        df.to_csv(csv_buffer, index=False)
        
        s3_client.put_object(Bucket=BUCKET_NAME, Key=s3_key, Body=csv_buffer.getvalue())
        print(f"[S3 Result] 가공된 데이터 저장 완료 -> s3://{BUCKET_NAME}/{s3_key}")
    except Exception as e:
        print(f"[Error] 결과 저장 실패: {e}")