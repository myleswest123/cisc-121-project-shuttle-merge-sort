import gradio as gr
import os
import random

def stops_to_text(stops): #Turns a list of stops into readable text
    text="[" #start with opening bracket
    i=0
    while i<len(stops): #go through each stop
        text=text+stops[i][0]+ " " + str(stops[i][1]) #add the name and count 
        if i < len(stops) -1: #if this isn't the last stop
            text=text + ", " #add a comma between stops
        i+=1
    return text+ "]" #return the text and close the bracket
                                    

def merge(list_1, list_2, steps): #Merges two sorted lists into one with highest number first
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
    steps.append("MERGE: " + stops_to_text(list_1) + " + " + stops_to_text(list_2) + " -> " + stops_to_text(list_m)) #record this merge for the display
    return list_m

def merge_sort(stops,steps): #Splits the list in half, sorts each and then merges them 
    if len(stops)<2: #base case, 0 or 1 stops is already sorted
        return stops
    
    mid=len(stops)//2 #find the middle
    left=stops[:mid] #first half
    right=stops[mid:] #second half
    steps.append("SPLIT: " + stops_to_text(stops) + " -> " + stops_to_text(left) + " and " + stops_to_text(right)) #record this split for the display

    left=merge_sort(left,steps) #sort the first half
    right=merge_sort(right,steps) #sort the second half
    return merge(left,right,steps) #merge the two sorted halves 

def read_stops(text): #Turns the users text into a list of (name,count) stops, or returns an error
    stops=[] #list to hold the valid stops 
    lines=text.split("\n") #cut the text into a list with one line per stop
    i=0
    while i<len(lines):
        line=lines[i].strip() #get the current line and remove extra spaces
        i+=1
        if line =="":
            continue #skip any blank line

        parts=line.split(",")
        if len(parts)!=2:
            return "Error: each line must be in the format  stop name, crowd count" #The parts must have a length of 2 as there is one for the count and one for the name of the stop

        name=parts[0].strip() #the stop name
        count=parts[1].strip() #the crowd count
        if name=="":
            return "Error: a stop name is missing" 
        if count.isdigit()==False: #the count must only have digits, no letters or negative signs 
            return "Error: crowd counts must be a whole number that is zero or more"

        stops.append((name,int(count))) #save the stop as (name,count)

    if len(stops)==0:
        return "Error: please enter at least one stop"
    return stops 

# ---------------- Visual display (written by Claude) ----------------
BLUE = "#3b82f6"    # left half
ORANGE = "#f59e0b"  # right half
GREEN = "#22c55e"   # merged / sorted result
GRAY = "#9ca3af"    # list before it is split


def draw_bars(stops, color, max_count):
    # Draw each stop as a horizontal bar, longer bar = more people
    out = "<div style='margin:6px 0 14px 0'>"
    i = 0
    while i < len(stops):
        name = html.escape(stops[i][0])
        count = stops[i][1]
        width = 2
        if max_count > 0:
            width = max(2, count * 100 // max_count)
        out = out + ("<div style='display:flex;align-items:center;margin:3px 0;font-family:sans-serif'>"
                     + "<div style='width:140px;font-size:14px'>" + name + "</div>"
                     + "<div style='flex:1;background:#f1f1f1;border-radius:4px'>"
                     + "<div style='width:" + str(width) + "%;background:" + color
                     + ";color:white;font-size:13px;padding:3px 6px;border-radius:4px;box-sizing:border-box'>"
                     + str(count) + "</div></div></div>")
        i += 1
    return out + "</div>"


def label(text, color):
    return ("<div style='font-family:sans-serif;font-weight:bold;color:" + color
            + ";margin-top:6px'>" + text + "</div>")


def draw_step(step, number, total, max_count):
    # Draw one SPLIT or MERGE step as coloured bar charts
    out = "<h3 style='font-family:sans-serif'>Step " + str(number) + " of " + str(total) + ": " + step[0] + "</h3>"
    if step[0] == "SPLIT":
        out = out + label("List before splitting", GRAY) + draw_bars(step[1], GRAY, max_count)
        out = out + label("Left half", BLUE) + draw_bars(step[2], BLUE, max_count)
        out = out + label("Right half", ORANGE) + draw_bars(step[3], ORANGE, max_count)
    else:
        out = out + label("Left half (already sorted)", BLUE) + draw_bars(step[1], BLUE, max_count)
        out = out + label("Right half (already sorted)", ORANGE) + draw_bars(step[2], ORANGE, max_count)
        out = out + label("Merged result: compare the front of each half, take the bigger count", GREEN)
        out = out + draw_bars(step[3], GREEN, max_count)
    return out


def run(text):
    # Called when the user clicks the Sort button
    stops = read_stops(text) #check the input and turn it into a list of stops
    if type(stops) == str: #an error message came back instead of a list
        error_page = "<p style='color:#dc2626;font-family:sans-serif;font-size:16px'>" + html.escape(stops) + "</p>"
        return stops, "", [error_page], gr.update(minimum=1, maximum=1, value=1), error_page, ""

    steps = [] #empty list that will record every split and merge
    ranked = merge_sort(stops, steps) #sort the stops highest count first

    # Biggest count, so every bar is drawn on the same scale
    max_count = 0
    i = 0
    while i < len(stops):
        if stops[i][1] > max_count:
            max_count = stops[i][1]
        i += 1

    # Text version of the steps + one picture per step for the slider
    output = ""
    pages = []
    i = 0
    while i < len(steps):
        step = steps[i]
        if step[0] == "SPLIT":
            output = output + str(i + 1) + ". SPLIT: " + stops_to_text(step[1]) + " -> " + stops_to_text(step[2]) + " and " + stops_to_text(step[3]) + "\n"
        else:
            output = output + str(i + 1) + ". MERGE: " + stops_to_text(step[1]) + " + " + stops_to_text(step[2]) + " -> " + stops_to_text(step[3]) + "\n"
        pages.append(draw_step(step, i + 1, len(steps), max_count))
        i += 1
    if len(pages) == 0:
        pages.append("<p style='font-family:sans-serif'>Only one stop, so it is already sorted. No splits or merges needed.</p>")

    # Final ranking as text and as a bar chart (top stop in green)
    output = output + "\nFINAL RANKING (most crowded first):\n"
    i = 0
    while i < len(ranked):
        output = output + str(i + 1) + ". " + ranked[i][0] + " - " + str(ranked[i][1]) + " people\n"
        i += 1
    final_chart = label("Final ranking (most crowded first)", GREEN)
    final_chart = final_chart + draw_bars(ranked[:1], GREEN, max_count) + draw_bars(ranked[1:], BLUE, max_count)

    answer = "Send the extra shuttle to " + ranked[0][0] + " (" + str(ranked[0][1]) + " people waiting)."
    slider = gr.update(minimum=1, maximum=len(pages), value=1)
    return answer, output, pages, slider, pages[0], final_chart


def play(pages):
    # Animate the sort: show each step one after another, about 1 second apart
    i = 0
    while i < len(pages):
        yield pages[i], gr.update(value=i + 1)
        time.sleep(1)
        i += 1


def show_step(number, pages):
    # Called when the user moves the slider
    number = int(number)
    if number < 1 or number > len(pages):
        return pages[0]
    return pages[number - 1]


def random_stops():
    # Make a random list of stops so the app is not tied to one example
    names = ["Union St", "Main St", "Princess St", "Division St",
             "Brock St", "King St", "West Campus", "Stauffer Library"]
    text = ""
    i = 0
    while i < len(names): #go through each stop name 
        text = text + names[i] + ", " + str(random.randint(0, 60)) + "\n" #add the name to a random count from 0 to 60
        i += 1
    return text


with gr.Blocks() as demo:
    gr.Markdown("# Shuttle Stop Crowd Ranking (Merge Sort)")
    gr.Markdown("Enter one stop per line like `Union St, 42`, then click **Sort**. "
                "The sort plays automatically, one step per second. Click **Play Again** to replay it, "
                "or drag the slider to go to any step. "
                "Colours: **gray** = list before splitting, **blue** = left half, "
                "**orange** = right half, **green** = merged (sorted) result.")

    input_box = gr.Textbox(label="Stops (one per line)", lines=8, value=random_stops())
    with gr.Row():
        sort_button = gr.Button("Sort", variant="primary")
        play_button = gr.Button("▶ Play Again")
        random_button = gr.Button("Random Stops")

    answer_box = gr.Textbox(label="Recommendation")
    final_chart = gr.HTML()

    pages = gr.State([])
    step_slider = gr.Slider(minimum=1, maximum=1, value=1, step=1, label="Step (drag to move through the sort)")
    step_view = gr.HTML()

    steps_box = gr.Textbox(label="All steps as text", lines=12)

    # Sort, then automatically animate through every step
    sort_button.click(run, inputs=input_box,
                      outputs=[answer_box, steps_box, pages, step_slider, step_view, final_chart]
                      ).then(play, inputs=pages, outputs=[step_view, step_slider])
    play_button.click(play, inputs=pages, outputs=[step_view, step_slider])
    step_slider.change(show_step, inputs=[step_slider, pages], outputs=step_view)
    random_button.click(random_stops, outputs=input_box)

demo.launch(server_name="0.0.0.0", server_port=int(os.environ.get("PORT", 7860)))
