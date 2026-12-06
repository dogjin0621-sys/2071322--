# 인공지능 시인

주제와 분위기, 연 수, 연당 행 수를 선택해 한국어 시를 생성하는 Streamlit 앱입니다.

## 주요 기능

- 서정적, 감성적, 유머러스, 희망적, 몽환적, 하이쿠 분위기 선택
- 1~6개 연 수 선택
- 연당 2~8행 선택
- OpenAI GPT-4o mini 기반 시 생성
- 로컬 `.env`와 Streamlit Community Cloud Secrets 지원

## 로컬 실행

```bash
pip install -r requirements.txt
streamlit run main.py
```

프로젝트 루트의 `.env` 파일에 API 키를 설정합니다.

```env
OPENAI_API_KEY=여기에_API_키를_입력
```

## Streamlit Community Cloud 배포

1. GitHub 저장소를 배포 앱으로 선택합니다.
2. `main.py`를 메인 파일로 지정합니다.
3. 앱의 Settings → Secrets에 다음을 입력합니다.

```toml
OPENAI_API_KEY="여기에_API_키를_입력"
```
