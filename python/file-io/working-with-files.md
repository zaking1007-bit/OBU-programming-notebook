# Working with Files  - In Class Notes#

**_Variables live in memory_
_Files live on disk_**

### Input File -> Your Program -> Output File ###

**Every File goes through 3 steps**
1. Open
2. Read or Write
3. Close

_"r" - read
"w" - write
"a" - append_

### "with" automatically closes the file ### 
`with open("notes.txt", "r", encoding="utf -8") as f:`
     `text = f.read`

#### We should always have a try/except block that tries to open the file before our program crashes ####
If the file cannot be found, we want to raise an error rather than having the code crash

## CSV - Comma Separated Values ##
### A table stored as text ###
Excel and Google Sheets can open and save as CSV files 
To adjust data in the CSV, use `split()`

## JSON - JavaScript Object Notation ##
### Python data saved as text ###



