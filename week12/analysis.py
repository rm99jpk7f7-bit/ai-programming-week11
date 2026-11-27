from pathlib import Path

import pandas as pd

df = pd.read_csv(Path(__file__).with_name("scores_2026.csv"))

print(df.shape) # (114, 5)
print(df["점수"].isna().sum())  # 6      ← 빈 칸이 몇 개인가
print(df.duplicated().sum())  # 4      ← 완전히 같은 행이 몇 개인가
print(df["반"].unique())  # ['2반' '1반' '1반 ']      ← 세 개?
print(df["과목"].unique())  # ['수학' '프로그래밍' '영어' '프로그래밍 ']
print(df["점수"].describe())  # max 999.0  min -5.0   ← 점수인데?


def 정제(df):
	정제된_df = df.copy()

	# 점수가 비어 있는 행을 삭제한다.
	정제된_df = 정제된_df.dropna(subset=["점수"])
	print(f"빈 점수 행 삭제 후: {len(정제된_df)}행")

	# 모든 열의 값이 같은 중복 행을 삭제한다.
	정제된_df = 정제된_df.drop_duplicates()
	print(f"중복 행 삭제 후: {len(정제된_df)}행")

	# 반과 과목의 앞뒤 공백을 제거한다.
	정제된_df["반"] = 정제된_df["반"].str.strip()
	정제된_df["과목"] = 정제된_df["과목"].str.strip()
	print(f"공백 제거 후: {len(정제된_df)}행")

	# 점수가 0점 이상 100점 이하인 행만 남긴다.
	정제된_df = 정제된_df[정제된_df["점수"].between(0, 100)].copy()
	정제된_df["점수"] = 정제된_df["점수"].astype(int)
	print(f"점수 범위 정제 후: {len(정제된_df)}행")

	return 정제된_df
df=정제(df)
정제된_df = df.copy()

df = df[df["과목"] == "수학"]
print(f"과목이 '수학'인 행 수: {len(df)}") 

print("반별 점수 평균:")
print(정제된_df.groupby("반")["점수"].mean())

print("과목과 반별 점수 평균:")
print(정제된_df.groupby(["과목", "반"])["점수"].mean())

# 반별 점수 통계를 계산하고 소수 둘째 자리까지 출력한다.
반별_통계 = 정제된_df.groupby("반").agg(
	개수=("점수", "count"),
	평균=("점수", "mean"),
	중앙값=("점수", "median"),
	최댓값=("점수", "max"),
).round(2)
print("반별 점수 통계:")
print(반별_통계.to_string(float_format="{:.2f}".format))





