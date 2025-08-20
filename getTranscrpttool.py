from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled
from youtube_transcript_api.formatters import TextFormatter
from state import State
import re

def getTranscript(state:State)->dict:
    link=state["link"]
    try:
        videoID = re.search(r"(?:v=|youtu\.be/)([^&]+)", link).group(1)

        # List all transcripts available for the video
        transcript_list = YouTubeTranscriptApi.list_transcripts(videoID)

        try:
            # Try to get English transcript
            transcript = transcript_list.find_transcript(['en'])
            state["isEnglishAvailable"]=True
        except:
            # If English not available, pick first available
            transcript = transcript_list.find_transcript([t.language_code for t in transcript_list])
            state["isEnglishAvailable"]=False

            # If it's translatable, translate to English
            if transcript.is_translatable:
                transcript = transcript.translate('en')
                state["isEnglishAvailable"]=True


        # Fetch the transcript
        transcript_data = transcript.fetch()

        # Format it
        formatter = TextFormatter()
        transcriptText = formatter.format_transcript(transcript_data)
        state["transcript"]=transcriptText
        return state
        
    
    except TranscriptsDisabled:
        return "Transcripts are disabled for this video."
    except Exception as e:
        return f"Error: {str(e)}"



def isEnglishAvailble(state:State):
    return state["isEnglishAvailable"]





