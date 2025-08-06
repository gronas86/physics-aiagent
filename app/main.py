import logging
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.openai_agent import create_agent_executor

# Initialize FastAPI app
app = FastAPI()
class QueryRequest(BaseModel):
    question: str

# Create query and response endpoint
@app.post('/query')
async def query(request: QueryRequest):
    try:
        agent_executor = create_agent_executor()
        response = agent_executor.invoke(
            {"input": request.question},
            config={"configurable": {"session_id": "default_session"}}
        )
        return {"answer": response["output"]}
    except Exception as e:
        logging.error(f"Error during agent execution: {e}")
        raise HTTPException(status_code=500, detail=str(e))
