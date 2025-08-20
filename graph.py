from state import State
from getTranscrpttool import getTranscript,isEnglishAvailble
from translateToEnglish import translateToEnglish
from converter import GetBlog
from langgraph.graph import StateGraph ,START,END



graphBuilder=StateGraph(State)

graphBuilder.add_node("GetTranscript",getTranscript)
graphBuilder.add_node("TranslateToEnglish",translateToEnglish)
graphBuilder.add_node("Output",GetBlog)
                   

graphBuilder.add_edge(START,"GetTranscript")                   
graphBuilder.add_conditional_edges(
    "GetTranscript",isEnglishAvailble,
    {
        True:"Output",
        False:"TranslateToEnglish"

    }                              
)                   
graphBuilder.add_edge("TranslateToEnglish","Output")
graphBuilder.add_edge("Output",END)

graph=graphBuilder.compile()

# initial_state = {"link": "https://youtu.be/zWUqM8p4ckA"}
test_input={
    "link":"https://youtu.be/zWUqM8p4ckA",  # Replace with any YouTube video link
    "transcript":"",
    "isEnglishAvailable":False,  # Initially assume English is not available
    "englishTranscript":"",
    "blogOutput":""
}

# Run the graph
final_state = graph.invoke(test_input)
print(final_state)


# g = graph.get_graph()
# png_bytes = g.draw_mermaid_png()
# with open("graph.png", "wb") as f:
#     f.write(png_bytes)