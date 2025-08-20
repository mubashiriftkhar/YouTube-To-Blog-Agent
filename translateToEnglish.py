from state import State
from client import client
def translateToEnglish(state:State)->dict:
  text_to_translate=state["transcript"]
  completion = client.chat.completions.create(
  extra_body={},
  model="meta-llama/llama-3.2-3b-instruct:free",
  messages = [
    {
        "role": "system",
        "content": (
            "You are an expert language translator. "
            "Your task is to analyze given Youtube Video transcript and translate it into English, "
            "ensuring that the original meaning, tone, and context are fully preserved. "
            "Do not omit details, and maintain proper grammar and natural readability in English."
        )
    },
    {
        "role": "user",
        "content": (
            f"""{text_to_translate}"""
        )
    }
]

)
  state["englishTranscript"]=completion.choices[0].message.content
  return state