# Merge Sort — Shuttle Stop Crowd Ranking

## Demo video/gif/screenshot of test

## Problem Breakdown & Computational Thinking

*Decomposition*
1. Get the input (stop names and crowd counts)
2. Split each line into the stop name and crowd number, and check if it is valid (no empty entries, unneeded spaces, or letters where numbers should go)
3. Merge sort the stops by crowd count
4. Show each split and merge step
5. Show the final ranking and recommended stop for the extra shuttle
   
*Abstraction*
- The only important details from each stop are the crowd count and the name
- The user will see the splits, merges, and final rankings but nothing else
  
*Pattern Recognition*
 - Merge sort repeats the same steps: continue splitting the list in half until each piece has one stop, then merge the pieces back together
 - Every merge compares the front stop of each half and takes the one with the bigger crowd count

*Algorithm Design*
- Input: one stop per line in the form 'Stop name, crowd count'
- Process: merge sort the stops by crowd count, highest first, recording every split and merge
- Output: each split/merge step, the final ranking, and the recommended stop for the extra shuttle 

*Flowchart*

<img width="275" height="400" alt="image" src="https://github.com/user-attachments/assets/5ade2fa2-0c84-4c01-841b-22eed211a53e" />


## Steps to Run

## Render Link

## Author & AI Acknowledgment
