import streamlit as st

st.set_page_config(page_title="課文生詞挖空練習卷生成器", layout="centered")
st.title("7. 自創工具 B：課文生詞挖空練習卷生成器")

text = st.text_area(
    "貼上課文或例句",
    value="今天天氣很好，我決定騎腳踏車去公園運動，順便買一杯飲料。",
    height=120,
)
targets_raw = st.text_input("輸入要挖空的詞彙（用逗號分隔）", value="天氣, 腳踏車, 飲料")

if st.button("產生挖空練習卷"):
    targets = [t.strip() for t in targets_raw.replace("，", ",").split(",") if t.strip()]
    quiz_text = text
    for idx, word in enumerate(targets, start=1):
        quiz_text = quiz_text.replace(word, f"（ {idx} ）")

    st.subheader("學生測驗卷")
    st.write(quiz_text)

    st.subheader("參考詞彙與解答")
    for idx, word in enumerate(targets, start=1):
        st.write(f"{idx}. {word}")
