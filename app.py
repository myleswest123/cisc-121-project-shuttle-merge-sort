import gradio as gr
import os

# TODO: merge sort with step tracking goes here
def merge(list_1, list_2): #Merge sort, this sorts the count by highest number 
    list_m=[] #creates an empty list
    i=0
    j=0
    while i<len(list_1) and j<len(list_2): #while both lists still have stops
        if list_1[i][1]>=list_2[j][1]: #compare crowd counts
            list_m.append(list_1[i]) #take the stop from list_1
            i+=1
        else:
            list_m.append(list_2[j]) #take the stop from list_2
            j+=1
    while i<len(list_1):
        list_m.append(list_1[i]) #add any leftover stops from list_1
        i+=1
    while j<len(list_2):
        list_m.append(list_2[j]) #add any leftover stops from list_2 
        j+=1
    return list_m

def merge_sort(stops):
    if len(stops)<2: #base case, 0 or 1 stops is already sorted
        return stops
    
    mid=len(stops)//2 #find the middle
    left=stops[:mid] #first half
    right=stops[mid:] #second half

    left=merge_sort(left) #sort the first half
    right=merge_sort(right) #sort the second half
    return merge(left,right) #merge the two sorted halves 


# TODO: Gradio interface goes here
with gr.Blocks() as demo:
    gr.Markdown("# Shuttle Stop Crowd Ranking (Merge Sort)")

demo.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 7860))
)
