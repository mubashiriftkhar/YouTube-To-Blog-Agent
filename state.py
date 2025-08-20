from pydantic import BaseModel


class State(BaseModel):
    link:str
    transcript:str
    isEnglishAvailable:bool
    englishTranscript:str
    blogOutput:str