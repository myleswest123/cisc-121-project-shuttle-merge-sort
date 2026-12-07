import gradio as gr
import os

# TODO: merge sort with step tracking goes here
def merge(list_1, list_2):
    list_m=[]
    i=0
    j=0
    while i<len(list_1) and j<len(list_2):
        if list_1[i][1]>=list_2[j][1]:
            list_m.append(list_1[i])
            i+=1
        else:
            list_m.append(list_2[j])
            j+=1
    while i<len(list_1):
        list_m.append(list_1[i])
        i+=1
    while j<len(list_2):
        list_m.append(list_2[j])
        j+=1
    return list_m

def merge_sort(stops):
    if len(stops)<2:
        return stops
    
    mid=len(stops)//2
    left=stops[:mid]
    right=stops[mid:]

    left=merge_sort(left)
    right=merge_sort(right)
    return merge(left,right)


# TODO: Gradio interface goes here
with gr.Blocks() as demo:
    gr.Markdown("# Shuttle Stop Crowd Ranking (Merge Sort)")

demo.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 7860))
)
