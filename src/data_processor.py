import pandas as pd
from datetime import datetime
from faker import Faker
import random

def generate_dummy_dataframe(num_rows: int = 1000) -> pd.DataFrame:
    """
    가짜 게임 로그 데이터를 생성하여 DataFrame으로 반환
    """
    fake = Faker()
    game_list = ['Legend of Legends', 'Overwatch', 'StarCraft']
    
    data = []
    for _ in range(num_rows):
        data.append({
            'user_id': fake.user_name(),
            'game_name': random.choice(game_list),
            'play_time_min': random.randint(5, 180),
            'score': random.randint(100, 50000),
            'date': datetime.now().strftime("%Y-%m-%d")
        })
    
    df = pd.DataFrame(data)
    print(f"[Data Gen] {num_rows}건 DataFrame 생성 완료")
    return df

def transform_raw_data(raw_data_body) -> pd.DataFrame:
    """
    S3 Body 객체를 읽어와 Pandas로 핵심 지표를 가공
    """
    # S3 Body를 CSV로 읽기
    df = pd.read_csv(raw_data_body)
    
    # 데이터 가공 (Pandas 핵심 로직)
    result_df = df.groupby('game_name').agg({
        'play_time_min': 'sum',
        'score': 'mean',
        'user_id': 'count'
    }).reset_index()
    
    result_df.columns = ['Game', 'Total_Play_Time', 'Avg_Score', 'Play_Count']
    
    print("[Pandas] 데이터 가공 완료")
    return result_df