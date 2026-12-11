# Merge Sort: Shuttle Stop Crowd Ranking

## Chosen Problem
Shuttle Stop Crowd Ranking: given a list of campus shuttle stops and how many people are waiting at each, rank the stops from most crowded to least crowded to decide where to send an extra shuttle. 

## Chosen Algorithm
Merge sort fits because:
- It is stable, so stops with the same crowd count stay in the order they were entered
- It always runs in O(n log n) regardless of how the input is ordered
- Its split and merge steps are easy to show one at a time

The user will see:
- An animation of every step as colored bar charts. Gray is the list before splitting, blue is the left half, orange is the right half, and green is the merged (sorted) result. Then the final ranking and the recommended stop.

Preconditions:
- None, the data doesn't need to be sorted first. The app will check that every entry has a valid crowd count and a name, and if not, display an error message

## Demo video/gif/screenshot of test

Random stops sorted with merge sort. The bars animate through every split and merge, and the final ranking recommendation is shown at the top 
![Test 1 top](Test%201%20Top.png)
![Test 1 random stops](Test%201%20Normal%20case-random%20stops.png)

## Problem Breakdown & Computational Thinking

*Decomposition*
1. Get the input (stop names and crowd counts)
2. Split each line into the stop name and crowd number, and check if it is valid (no empty entries, a missing comma, or letters where numbers should go)
3. Merge sort the stops by crowd count
4. Show each split and merge step
5. Show the final ranking and recommended stop for the extra shuttle
   
*Abstraction*
- The only important details from each stop are the name and crowd count
- Shown to the user: each split, each merge, the final ranking, and the recommended stop
- Hidden from the user: recursive calls, index variables, and how the input text is processed 
  
*Pattern Recognition*
 - Merge sort repeats the same steps: continue splitting the list in half until each piece has one stop, then merge the pieces back together
 - Every merge compares the front stop of each half and takes the one with the bigger crowd count

*Algorithm Design*
- Input: one stop per line in the form 'Stop name, crowd count'
- Process: merge sort the stops by crowd count, highest first, recording every split and merge
- Output: each split/merge step, the final ranking, and the recommended stop for the extra shuttle
- Data structure: a list of tuples '(stop_name, crowd_count)', where the stop_name is a string and crowd_count is an integer
- Graphical User Interface (GUI): a text box for input, Sort / Play Again / Random Stops buttons, a recommendation box, colored bar charts for the final ranking and each step, a slider to move through the steps, and a text version of all steps

*Flowchart*

<img width="275" height="400" alt="image" src="https://github.com/user-attachments/assets/5ade2fa2-0c84-4c01-841b-22eed211a53e" />


## Steps to Run

1. Install Python 3.
2. Download or clone this repository.
3. In a terminal, open the project folder and run: pip install -r requirements.txt
4. Run: python app.py
5. Open http://localhost:7860 in your browser.
   
requirements.txt contains: gradio

## Render Link

https://cisc-121-project-shuttle-merge-sort.onrender.com/

Deployed on Render per the instructor's updated instructions. The free tier sleeps when unused, so the first load can take up to a minute.

## Testing

All tests were run on the deployed Render app.

| # | Test | Input | Expected | Actual |
|---|---|---|---|---|
| 1 | Normal case | Random Stops (8 stops) | Ranked most to least crowded, animation plays | ✅ King St (53) recommended, all steps shown |
| 2 | Tie (stability) | `Bagot St, 15` / `Albert St, 15` | Bagot St stays first (typed first) | ✅ Bagot St first, so merge sort is stable |
| 3 | One stop | `Brock St, 42` | No splits/merges, Brock St recommended | ✅ "Only one stop, so it is already sorted" |
| 4 | Already sorted | `Bagot St, 41` / `Brock St, 36` / `Princess St, 11` | Same order | ✅ 41, 36, 11 |
| 5 | Reverse order | `Princess St, 11` / `Brock St, 36` / `Bagot St, 40` | Fully reversed | ✅ 40, 36, 11 |
| 6 | Letters in count | `Princess St, ABC` | Error message | ✅ "crowd counts must be a whole number that is zero or more" |
| 7 | Negative number | `Princess St, -5` | Error message | ✅ Same error |
| 8 | No comma | `Princess St 12` | Error message | ✅ "each line must be in the format stop name, crowd count" |
| 9 | Missing name | `, 16` | Error message | ✅ "a stop name is missing" |
| 10 | Empty box | (nothing) | Error message | ✅ "please enter at least one stop" |
| 11 | Extra spaces + blank line | `  Bagot St,  5` / (blank) / `Albert St, 19` | Spaces and blank lines ignored | ✅ Albert St (19), Bagot St (5) |

Note: In test 1, Union St and West Campus were tied at 6, and Union St (entered first) stayed ahead, which shows stability on random data too.

### Screenshots
**Test 2: Tie (stability)**
![Test 2](Test%202%20equal%20crowd%20count.png)

**Test 3: One stop**
![Test 3](Test%203%20one%20stop.png)

**Test 4: Already sorted**
![Test 4](Test%204%20alredy%20sorted.png)

**Test 5: Reverse order**
![Test 5](Test%205%20reverse%20order.png)

**Test 6: Letters in count**
![Test 6](Test%206%20letters%20in%20crowd%20count.png)

**Test 7: Negative number**
![Test 7](Test%207%20negative%20crowd%20count.png)

**Test 8: No comma**
![Test 8](Test%208%20no%20comma.png)

**Test 9: Missing name**
![Test 9](Test%209%20missing%20name.png)

**Test 10: Empty box**
![Test 10](Test%2010%20empty%20box.png)

**Test 11: Extra spaces and blank lines**
![Test 11](Test%2011%20extra%20spaces%20and%20blank%20lines.png)

## Author & AI Acknowledgment

**Author:** Myles West, CISC 121, Fall 2026

**AI use (Level 4, permitted by the project guidelines):** I used Claude (Anthropic) as a tutor and coding assistant for this project.

**What I wrote myself (with Claude correcting my errors, but final revision was done by me):**
- merge and merge_sort: the full merge sort algorithm
- random_stops
- Most of read_stops (splitting the input into lines, the loop, skipping blank lines, splitting at the comma, and checking the format). Claude explained .split(), \n and .isdigit(), and helped write the remaining checks and error messages.
- The computational thinking answers (decomposition, pattern recognition, abstraction, algorithm design) and the flowchart (hand-drawn by me, structure/errors fixed using Claude)
- All testing: I ran every test case on the live app and took the screenshots

**What Claude/AI wrote:**
- stops_to_text (I typed and commented it from Claude's version)
- The step-recording lines (steps.append) inside merge and merge_sort
- run, and all the visual display code: the bar charts (draw_bars, draw_step, label), the animation (play), and the slider (show_step)
- The Gradio interface
- Help with README wording and formatting, Render deployment steps, the testing plan, and fixing a deployment error

**Sources:** CISC 121 lecture slides (merge sort), Gradio documentation, Render deployment instructions from the course.
