# ⛅ Weather Chatbot

Streamlit + OpenAI API로 구현한 날씨 전문 챗봇.
LLM 기초 개념(컨텍스트 주입, 메시지 배열, 스트리밍)을 직접 손으로 익히기 위한 첫 번째 프로젝트.

## 핵심 개념

GPT는 실시간 날씨를 모른다. 외부 API로 데이터를 가져와 메시지 컨텍스트에 주입하면 정확한 답변이 가능해진다.

```
사용자 입력 → 도시명 감지 → OpenWeatherMap API 호출
    → 날씨 데이터를 컨텍스트에 주입 → GPT 스트리밍 응답
```

## 기술 스택

| 역할 | 기술 |
|---|---|
| UI | Streamlit |
| LLM | OpenAI API (gpt-4o-mini) |
| 날씨 데이터 | OpenWeatherMap API |
| 환경 관리 | uv |

## 실행 방법

**1. 의존성 설치**
```bash
uv sync
```

**2. 환경변수 설정**
```bash
cp .env.example .env
# .env 파일에 API 키 입력
```

**3. 앱 실행**
```bash
uv run streamlit run app.py
```

## 환경변수

```
OPENAI_API_KEY=your_openai_api_key
WEATHER_API_KEY=your_openweathermap_api_key
```

- OpenAI API 키: https://platform.openai.com
- OpenWeatherMap API 키: https://openweathermap.org/api (무료 플랜 사용 가능)

## 지원 도시

서울, 부산, 인천, 대구, 대전, 광주, 울산, 수원, 제주,
도쿄, 오사카, 뉴욕, 런던, 파리, 베이징, 상하이, 방콕, 싱가포르, 시드니
