
import streamlit as st

import streamlit as st
import pandas as pd
import numpy as np

st.title('데이터 시각화 데모')

# 예시 데이터 생성
data = {
	'연도': [2021, 2022, 2023, 2024],
	'매출': [100, 150, 200, 250],
	'비용': [80, 120, 160, 180],
}
df = pd.DataFrame(data)

st.subheader('데이터 미리보기')
st.dataframe(df)

st.subheader('연도별 매출/비용 추이 (라인 차트)')
st.line_chart(df.set_index('연도'))

st.subheader('연도별 매출/비용 비교 (막대 차트)')
st.bar_chart(df.set_index('연도'))

st.subheader('2024년 매출과 비용 비율 (파이 차트)')
import matplotlib.pyplot as plt
from matplotlib import font_manager, rc
import os

# NanumGothic 폰트 경로 지정 및 설정
font_path = os.path.join(os.path.dirname(__file__), '../fonts/NanumGothic-Regular.ttf')
font_manager.fontManager.addfont(font_path)
plt.rc('font', family='NanumGothic')

fig, ax = plt.subplots()
labels = ['매출', '비용']
sizes = [df.loc[df['연도'] == 2024, '매출'].values[0], df.loc[df['연도'] == 2024, '비용'].values[0]]
ax.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90)
ax.axis('equal')
st.pyplot(fig)
