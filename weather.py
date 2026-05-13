import os
import requests
from dotenv import load_dotenv

load_dotenv()

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

WEATHER_KEYWORDS = ["날씨", "기온", "온도", "비", "눈", "맑음", "흐림", "습도", "바람", "더워", "추워", "weather"]

# 주요 도시 한국어 → 영어 매핑
CITY_MAP = {
    "서울": "Seoul", "부산": "Busan", "인천": "Incheon", "대구": "Daegu",
    "대전": "Daejeon", "광주": "Gwangju", "울산": "Ulsan", "수원": "Suwon",
    "제주": "Jeju", "도쿄": "Tokyo", "오사카": "Osaka", "뉴욕": "New York",
    "런던": "London", "파리": "Paris", "베이징": "Beijing", "상하이": "Shanghai",
    "방콕": "Bangkok", "싱가포르": "Singapore", "시드니": "Sydney",
}


def extract_city(text: str) -> str | None:
    for korean, english in CITY_MAP.items():
        if korean in text:
            return english
    return None


def is_weather_query(text: str) -> bool:
    # 날씨 키워드 또는 알려진 도시명이 있으면 날씨 쿼리로 판단
    has_keyword = any(keyword in text for keyword in WEATHER_KEYWORDS)
    has_city = extract_city(text) is not None
    return has_keyword or has_city


def get_weather(query: str) -> str | None:
    city = extract_city(query)
    if not city:
        return None

    try:
        response = requests.get(
            BASE_URL,
            params={"q": city, "appid": WEATHER_API_KEY, "units": "metric", "lang": "kr"},
            timeout=5,
        )
        response.raise_for_status()
        d = response.json()

        return (
            f"도시: {d['name']}\n"
            f"날씨: {d['weather'][0]['description']}\n"
            f"기온: {d['main']['temp']}°C (체감 {d['main']['feels_like']}°C)\n"
            f"최저/최고: {d['main']['temp_min']}°C / {d['main']['temp_max']}°C\n"
            f"습도: {d['main']['humidity']}%\n"
            f"바람: {d['wind']['speed']}m/s"
        )
    except requests.exceptions.HTTPError as e:
        return f"날씨 API 오류: {e.response.status_code}"
    except Exception as e:
        return f"날씨 데이터를 가져오지 못했습니다: {e}"
