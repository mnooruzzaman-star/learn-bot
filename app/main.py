from fastapi import FastAPI

from app.schemas.chat import ChatRequest

from app.graph.builder import graph
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/chat")
async def chat(payload: ChatRequest):

    result = await graph.ainvoke({

        "messages": [],

        "user_input": payload.message,

        "intent": "",

        "safety_status": "",

        "safety_flags": [],

        "agent_response": "",

        "tool_calls_made": [],

        "processing_metadata": {}
    })

    return {
        "response": result["agent_response"],
        "intent": result.get("intent"),
        "safety_status": result.get("safety_status")
    }