# To Start the server run the following comand in cmd
# uvicorn app:app --reload
# curl -X POST -F "file=@test_image.jpg" http://127.0.0.1:8000/predict
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from getTranscrpttool import getTranscript
from converter import GetBlog

app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
class QueryGetter(BaseModel):
    query:str

@app.post('/convert')
def QueryResult(request:QueryGetter):
   TranscriptText=getTranscript(link=request.query)
   
   try:
        result=GetBlog(TranscriptText)
        return {"response": result}
   except Exception as e:
        return {"response": f"Error: {str(e)}"}