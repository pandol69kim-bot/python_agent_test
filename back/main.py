from tkinter import E
from dotenv import load_dotenv #
from pydantic import BaseModel # 데이터 타입 정의
from typing import Any, List, Dict, Annotated # 타입 힌트
from fastapi import FastAPI, HTTPException # 'FastApi' -> 'FastAPI' (대소문자 수정)
from fastapi.middleware.cors import CORSMiddleware

# agent용
# from agent import process_query
# from agent_cheff import process_query
# from agent_news import process_query
from agent_medic import process_query


# 1. 환경 변수 로드 (.env 파일에 저장된 API 키 등을 가져옴)
load_dotenv()

# 타입 정의
class ChatMessage(BaseModel):
    role: str
    parts: List[Dict[str, str]]


class ChatRequest(BaseModel):
    contents: List[ChatMessage]


class ChatCandidate(BaseModel): # 챗봇 답변 타입
    content: ChatMessage


class ChatResponse(BaseModel):
    candidates: List[ChatCandidate]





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

# 상태 초기화
app.state.conversation_history = []

@app.post("/chat")
async def chat_end_point(request: ChatRequest):
    """
        법률 관련 질문에 답해 드립니다.
    """

    try:
        conversation_history = app.state.conversation_history

        # 현재 사용사의 입력 메시지 가져오기
        current_user_message = request.contents[-1].parts[0].get('text', '') if request.contents else ""

        response = await process_query(current_user_message, conversation_history)
        print(response)

        return ChatResponse(
            candidates=[
                ChatCandidate(
                    content=ChatMessage(  # { } 대신 ( ) 사용
                        role="model",
                        parts=[
                            {'text': response}
                        ]
                    )
                )
            ]
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"오류발생 {e}")   



if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)


