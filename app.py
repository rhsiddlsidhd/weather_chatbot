import os
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
from weather import get_weather, is_weather_query

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = """당신은 친절하고 전문적인 날씨 안내 챗봇입니다.
사용자가 날씨에 대해 물어보면 제공된 실시간 날씨 데이터를 바탕으로 정확하게 답변합니다.
날씨 외의 주제에 대해서는 "저는 날씨 전문 챗봇이라 해당 주제는 답변하기 어렵습니다"라고 안내합니다.
항상 한국어로 답변합니다."""

st.set_page_config(page_title="날씨 챗봇", page_icon="⛅")
st.title("⛅ 날씨 챗봇")

# 사이드바
with st.sidebar:
    st.header("설정")
    if st.button("대화 초기화", use_container_width=True):
        st.session_state.messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        st.rerun()
    st.caption("서울, 부산, 도쿄, 뉴욕 등 주요 도시의 날씨를 물어보세요.")

# 첫 실행 시 시스템 메시지로 초기화
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": SYSTEM_PROMPT}]

# 대화 히스토리 출력 (시스템 메시지 제외)
for message in st.session_state.messages[1:]:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 사용자 입력 처리
if prompt := st.chat_input("날씨가 궁금한 도시를 물어보세요!"):
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    # 날씨 쿼리면 실시간 데이터를 컨텍스트에 주입
    api_messages = list(st.session_state.messages)
    if is_weather_query(prompt):
        weather_data = get_weather(prompt)
        if weather_data:
            api_messages[-1] = {
                "role": "user",
                "content": f"{prompt}\n\n[날씨 데이터]\n{weather_data}",
            }

    # 스트리밍 응답
    with st.chat_message("assistant"):
        stream = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=api_messages,
            stream=True,
        )
        response = st.write_stream(
            chunk.choices[0].delta.content
            for chunk in stream
            if chunk.choices[0].delta.content
        )

    st.session_state.messages.append({"role": "assistant", "content": response})
