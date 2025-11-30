import os
from src import s3_manager, data_processor, config
from datetime import datetime

def run_etl_pipeline():
    """
    ETL 파이프라인의 전체 실행 흐름을 정의합니다.
    """
    print("배치 파이프라인 시작...")
    current_date = datetime.now().strftime('%Y%m%d')

    # --- E (Extract) 단계 ---
    # 1. 원본 데이터 생성 (실제 환경에서는 API 호출이나 DB 덤프)
    raw_df = data_processor.generate_dummy_dataframe(num_rows=1500)
    
    # 임시 로컬 파일 생성 후 S3 업로드
    raw_filename = f"game_log_{current_date}.csv"
    raw_df.to_csv(raw_filename, index=False)
    
    raw_s3_key = s3_manager.upload_file_to_s3(
        raw_filename, 
        config.RAW_FOLDER
    )

    # 2. S3에서 Raw 데이터 읽어오기
    raw_data_body = s3_manager.read_data_from_s3(raw_s3_key)

    # --- T (Transform) 단계 ---
    if raw_data_body:
        # 3. 데이터 가공
        processed_df = data_processor.transform_raw_data(raw_data_body)
        
        # --- L (Load) 단계 ---
        if processed_df is not None:
            # 4. 가공된 데이터를 S3에 최종 저장
            result_filename = f"daily_summary_{current_date}.csv"
            result_s3_key = f"{config.PROCESSED_FOLDER}/{result_filename}"
            
            s3_manager.save_dataframe_to_s3(processed_df, result_s3_key)
            
    # 후처리: 로컬에 남은 파일 정리
    os.remove(raw_filename)
    print("\n파이프라인 종료 완료!")

if __name__ == "__main__":
    run_etl_pipeline()