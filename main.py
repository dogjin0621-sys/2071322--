import os

import streamlit as st
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI


load_dotenv()

st.set_page_config(
    page_title="인공지능 시인",
    page_icon="✍️",
    layout="centered",
)


def get_openai_api_key() -> str:
    if "OPENAI_API_KEY" in st.secrets:
        return str(st.secrets["OPENAI_API_KEY"])
    return os.getenv("OPENAI_API_KEY", "")


st.title("✍️ 인공지능 시인")
st.caption("주제와 분위기, 분량을 선택해 나만의 시를 만들어 보세요.")

subject = st.text_input("시의 주제", placeholder="예: 매미")

col1, col2 = st.columns(2)
with col1:
    mood = st.selectbox(
        "시의 분위기",
        ("서정적", "감성적", "유머러스", "희망적인", "몽환적인", "하이쿠"),
    )
with col2:
    stanza_count = st.select_slider(
        "연 수",
        options=range(1, 7),
        value=3,
    )

line_count = st.slider(
    "연당 행 수",
    min_value=2,
    max_value=8,
    value=4,
)


def build_prompt() -> str:
    style_instruction = {
        "서정적": "차분하고 서정적인 어조",
        "감성적": "따뜻하고 감성적인 어조",
        "유머러스": "재치 있고 유머러스한 어조",
        "희망적인": "밝고 희망적인 어조",
        "몽환적인": "몽환적이고 비유적인 어조",
        "하이쿠": "전통 하이쿠의 간결함과 계절감을 살린 어조",
    }[mood]

    return (
        f"'{subject.strip()}'을 주제로 한국어 시를 써줘.\n"
        f"분위기: {style_instruction}\n"
        f"구성: 정확히 {stanza_count}개의 연으로 작성하고, "
        f"각 연은 정확히 {line_count}행으로 작성해줘.\n"
        "시의 제목을 맨 위에 작성하고 제목 아래에 시 본문을 연 단위로 나눠 보여줘.\n"
        "설명이나 해설은 붙이지 말고 시와 제목만 출력해줘."
    )


if st.button("시 작성", type="primary", use_container_width=True):
    if not subject.strip():
        st.warning("시의 주제를 먼저 입력해주세요!")
    else:
        api_key = get_openai_api_key()
        if not api_key:
            st.error(
                "OPENAI_API_KEY가 설정되지 않았습니다. "
                "로컬에서는 .env에 키를, 배포 환경에서는 Secrets에 키를 설정해주세요."
            )
        else:
            try:
                chat_model = ChatOpenAI(
                    model="gpt-4o-mini",
                    temperature=0.8,
                    api_key=api_key,
                )
                with st.spinner("시를 작성하고 있습니다..."):
                    result = chat_model.invoke(build_prompt())
                st.divider()
                st.markdown(result.content)
            except Exception as exc:
                st.error(f"시 생성 중 오류가 발생했습니다: {exc}")
