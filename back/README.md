# 기술 사양서 (법률 관련 채팅 서비스)

## 1. 개요
- 목적: 법률 관련 질문에 대해 한국어로 답변하는 채팅 서비스 제공
- 형태: FastAPI 기반 REST API + LLM 에이전트 기반 응답 생성
- 주요 기능: 법률 질문 응답, 웹 검색(법률 정보) 보조, 대화 맥락 유지

## 2. 시스템 구성
- 백엔드: Python, FastAPI
- LLM 엔진: LangChain + LangGraph(ReAct)
- 검색 도구: Tavily Search
- 런타임: Uvicorn

## 3. 디렉터리 구조
```
back/
  agent.py       # LLM 에이전트 로직
  main.py        # FastAPI 엔드포인트
  pyproject.toml # 의존성/프로젝트 설정
  README.md
```

## 4. 주요 모듈 설명
### 4.1 agent.py
- 역할: LLM 에이전트 구성 및 대화 처리
- 핵심 기능:
  - 환경 변수 로드 (`OPENAI_API_KEY`, `TRAVILY_API_KEY`)
  - `ChatOpenAI` 설정
  - `TavilySearchResults` 도구 설정
  - `create_react_agent`로 에이전트 생성
  - `process_query(query, conversation_history)` 비동기 처리

### 4.2 main.py
- 역할: FastAPI API 서버
- 핵심 기능:
  - CORS 설정(전체 허용)
  - 기본 루트 `/` 응답
  - `/chat` 엔드포인트(현재 미구현)
  - Uvicorn 실행

## 5. API 명세
### 5.1 `GET /`
- 설명: 서비스 상태 확인
- 응답 예시:
```json
{ "message": "법률 관련 채팅 서비스" }
```

### 5.2 `GET /chat`
- 설명: 채팅 요청 (미구현)
- 상태: 현재 `pass`로 처리됨

## 6. LLM 프롬프트 정책
- 법률 질문만 응답
- 비법률 질문 시 법률 질문만 가능하다는 안내
- 인사 입력 시: “반갑습니다. 어떤 법률을 알려드릴까요?”
- 한국어로만 응답

## 7. 환경 변수
- `OPENAI_API_KEY`: OpenAI API 키
- `TRAVILY_API_KEY`: Tavily 검색 API 키

## 8. 실행 방법 (백엔드)
1. `.env` 파일에 API 키 설정
2. 서버 실행
```bash
uvicorn main:app --reload
```

## 9. 제한 사항 및 개선 필요 항목
- `/chat` 엔드포인트 미구현
- 에이전트 예외 처리 범위 제한
- 대화 기록 저장 방식 개선 필요
- 운영환경에서는 CORS 도메인 제한 필요

## 10. 보안 및 준수
- API 키는 환경 변수로 관리
- 로그에 민감 정보 출력 금지 권장

## 11. 변경 이력
- 2026-02-09: 초안 작성
