from state import State
from client import client






def GetBlog(state:State)->dict:
    transcript=state["transcript"]
  
    completion = client.chat.completions.create(
    extra_headers={},
    extra_body={},
    model="meta-llama/llama-3.2-3b-instruct:free",
    messages=[
       {
    "role": "system",
    "content": (
      "You are a professional content writer specializing in transforming raw transcripts into polished, production-ready blog posts. "
      "You strictly follow industry standards in formatting, tone, and structure. "
      "You think step-by-step before generating the final blog. First, you will analyze the transcript to identify the key themes, arguments, and takeaways. "
      "Then, you will organize the information into a logical structure with proper flow. "
      "Finally, you will write the blog using a professional tone, with clearly defined headings (H2/H3), paragraphs, and optional bullet points or code blocks when relevant. "
      "Always write factually, concisely, and avoid unnecessary content or repetition. "
      "Do not include any part of the transcript verbatim unless it's a quote. "
      "Do not mention the video or the transcript itself. Your final output must feel like a standalone, professional blog post."
    )
  },
  {
    "role": "user",
    "content": "Context:\n" +
      transcript + 
      "\n\nStep-by-step, think through the main ideas in the transcript, identify the important points, and convert it into a clear, structured, industry-standard blog post.\n\n" +
      "Write the blog below:\n"
  }
    ]
    )
    response=completion.choices[0].message.content
    htmlResponse=ConvertTOHTML(response)

    state["blogOutput"]=htmlResponse
    return state


def ConvertTOHTML(answer):
    converter = client.chat.completions.create(
    extra_body={},
    model="meta-llama/llama-3.2-3b-instruct:free",
    messages = [
        {
            "role": "system",
            "content": (
                "You are an expert of writing HTML code. "
                "You have to convert the provided content into raw HTML using proper HTML tags. "
                "Do not include the <html>, <head>, or <body> tags. "
                "Your answer must be just raw HTML inside the body section. "
                "First, think step by step on how to break down the content logically into headings, paragraphs, and other relevant HTML structures. "
                "Then output the final raw HTML code only."
            )
        },
        {
            "role": "user",
            "content": f"""
Content:
{answer}

Step 1: Analyze the content and decide the suitable HTML tags (like <h1>, <h2>, <p>, <ul>, <li>, etc.).

Step 2: Think step by step about the logical structure and formatting.

Step 3: Output the final raw HTML code without explanations or extra text, just the HTML code.

Answer:
"""
        }
    ]
)
    return converter.choices[0].message.content
# transcript=getTranscript('https://youtu.be/Vpchh74tU3U')
# blogHTML=GetBlog(transcript=transcript)
# print(blogHTML)



