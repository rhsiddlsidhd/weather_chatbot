# CLAUDE.md (프로젝트)

> 공통 규칙 및 Notion 페이지 ID 테이블은 전역 ~/.claude/CLAUDE.md 참고

## 프로젝트 컨텍스트

- **프로젝트**: #001 · Simple Chatbot — LLM Fundamentals ✅ 완료
- **목표**: Streamlit + OpenAI API로 날씨 전문 챗봇을 구현하며 LLM 기초 개념을 몸으로 익힌다
- **학습 단계**: 1단계 — LLM Fundamentals
- **사용 기술**: Python, Streamlit, OpenAI API
- **Python 환경**: uv (Python 3.14.3, .venv)

### 파일 구조

```
weather_chatbot/
├── app.py          # Streamlit 메인 앱
├── weather.py      # OpenWeatherMap API 호출 함수
├── .env            # API 키 (OPENAI_API_KEY, WEATHER_API_KEY)
└── pyproject.toml  # uv 의존성 관리
```

---

## Notion 기록 위치

| 내용 | 페이지 | 섹션 |
|---|---|---|
| 코드 작업 과정 | #001 · Simple Chatbot | 과정 기록 |
| 토큰/컨텍스트 인사이트 | Tokens & Context Window | 업데이트 이력 |
| 프롬프트 인사이트 | Prompt Engineering | 업데이트 이력 |
