import streamlit as st

st.set_page_config(page_title="Information Gap 工作單生成器", layout="centered")
st.title("5. Information Gap（資訊差）工作單生成器")

topic = st.text_input("活動主題", value="週末行程安排")
raw_rows = st.text_area(
    "請輸入項目與兩欄資訊（每行格式：項目, 資訊A, 資訊B）",
    value="星期六上午, 去看電影, ？（問同學）\n星期六下午, ？（問同學）, 去逛夜市\n星期日中午, 吃牛肉麵, ？（問同學）",
    height=130,
)

if st.button("生成工作單"):
    lines = [line.strip() for line in raw_rows.splitlines() if line.strip()]
    parsed = []
    for line in lines:
        parts = [p.strip() for p in line.split(",")]
        if len(parts) >= 3:
            parsed.append((parts[0], parts[1], parts[2]))

    st.subheader(f"主題：{topic}")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 學生 A 工作單")
        st.table([{"時間/項目": p[0], "學生 A 資訊": p[1], "學生 B 資訊": "？"} for p in parsed])

    with col2:
        st.markdown("### 學生 B 工作單")
        st.table([{"時間/項目": p[0], "學生 A 資訊": "？", "學生 B 資訊": p[2]} for p in parsed])
