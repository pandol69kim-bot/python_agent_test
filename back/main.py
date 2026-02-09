from dotenv import load_dotenv #
from pydantic import BaseModel # 데이터 타입 정의
from typing import List, Dict, Annotated # 타입 힌트
from fastapi import FastAPI, HTTPException # 'FastApi' -> 'FastAPI' (대소문자 수정)
from fastapi.middleware.cors import CORSMiddleware

# 1. 환경 변수 로드 (.env 파일에 저장된 API 키 등을 가져옴)
load_dotenv()

# 2. FastAPI 앱 인스턴스 생성
app = FastAPI()

app = FastAPI(title="법률 관련 채팅 서비스 API", description="법률관련 질문에 답변드립니다.")


# 3. CORS 설정 (프론트엔드와 통신 시 필수)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 실제 서비스 시에는 특정 도메인으로 제한 권장
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# 


@app.get("/")
async def root():
    return {'message': '법률 관련 채팅 서비스'}


@app.get("/chat")
async def chat_end_point():
    pass



if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)


