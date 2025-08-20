from dotenv import load_dotenv
import os
from openai import OpenAI
load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("Deep_Seek_Key"),
    )