import random
import streamlit as st

st.set_page_config(page_title="課堂分組與抽籤器", layout="centered")
st.title("8. 自創工具 C：課堂分組與抽籤器")

names_raw = st.text_area(
    "輸入學生名單（一行一位）",
    value="王小明\n林美玲\n陳志豪\n張雅婷\n李冠宇\n黃怡君",
    height=150,
)
group_size = st.number_input("每組人數", min_value=2, max_value=10, value=2)

names = [n.strip() for n in names_raw.splitlines() if n.strip()]

col1, col2 = st.columns(2)
with col1:
    if st.button("隨機抽點一位學生"):
        if names:
            st.success(f"抽中同學：**{random.choice(names)}**")
        else:
            st.warning("請先輸入名單")

with col2:
    if st.button("一鍵隨機分組"):
        if names:
            shuffled = names.copy()
            random.shuffle(shuffled)
            groups = [shuffled[i:i + int(group_size)] for i in range(0, len(shuffled), int(group_size))]
            for idx, g in enumerate(groups, start=1):
                st.write(f"**第 {idx} 組**：" + "、".join(g))
        else:
            st.warning("請先輸入名單")
