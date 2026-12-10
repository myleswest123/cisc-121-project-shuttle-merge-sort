## Chosen Problem
Shuttle Stop Crowd Ranking: given a list of campus shuttle stops and how many people are waiting at each, rank the stops from most crowded to least crowded to decide where to send an extra shuttle. 

## Chosen Algorithm
Merge sort fits because:
- It is stable, so stops with the same crowd count stay in the order they were entered
- It always runs in O(n log n) regardless of how the input is ordered
- Its split and merge steps are easy to show one at a time

The user will see:
- Every split and merge step, along with the final ranking table

Preconditions:
- None, the data doesn't need to be sorted first. The app will check that every entry has a valid crowd count and a name, and if not, display an error message

## Demo video/gif/screenshot of test

Random stops sorted with merge sort. The bars animate through every split and merge, and the final ranking recommendation is shown at the top 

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
- Graphical User Interface (GUI): a text box for inputs, a Sort button, a results table for final ranking, and a text box showing each step

*Flowchart*

<img width="275" height="400" alt="image" src="https://github.com/user-attachments/assets/5ade2fa2-0c84-4c01-841b-22eed211a53e" />


## Steps to Run

## Render Link

## Testing

## Author & AI Acknowledgment
