# CISC-102-Project-Dinner-Party-

**CISC-121 | Queen's University**

## 🎬 Demo Video

[Watch the Project Demonstration](assets/YOUR_VIDEO_LINK)

*Instructions: Replace the link above with your own 30–120 second demonstration video. Show your application in action and explain its main features. You can also upload your video directly by dragging and dropping it into the GitHub README editor.*

## Project Description

**Dinner Party** is an app built with Tkinter that shows how backtracking works. Users add up to five guests, choose which pairs hold grudges, and the program tries to seat everyone at a round table so that no two enemies (guests with grudges) sit side by side. Backtracking was a hard concept for me to learn and visualize: a function calls on itself, it explores, but it's hard to follow these chain of function calls and why and when choices are valid or undone. The app records every step of the search/solution (each guest who sits down, each clash, and each guest leaving the table - backtrack) and lets users move through those steps with 'Back' and 'Next' buttons. The intended users of the program are for students learning recursion and backtracking, and for instructors who want a visual way to explain the algorithm.

## Screenshots

*Figure 1: Main application interface when first opened.*

![Initial Frame](assets/projectss_initial_frame.png)

*Figure 2: Error message when an invalid guest name is entered.*

![Guest Error](assets/projectss_guest_error.png)

*Figure 3: Guests added with no grudges.*

![Guests and Grudges, No Grudges](assets/projectss_guestandgrudges_nogrudges.png)

*Figure 4: Error message when an invalid grudge is entered.*

![Grudges Error](assets/projectss_grudges_error.png)

*Figure 5: After submitting, the first step of the solution is shown and the inputs are disabled.*

![Submitted Initial Frame](assets/projectss_submitted_initialframe.png)

*Figure 6: Middle of the way through the search.*

![Submitted Middle Frame](assets/projectss_submitted_midframe.png)

*Figure 7: The final step, with everyone seated (or no seating possible).*

![Submitted Final Frame](assets/projectss_submitted_finalframe.png)

## Features

* Add up to 5 guests by typing a name and clicking **Add Guest**.
* Add grudges between two guests using the **Guest** and **Hates** fields. Grudges go both ways.
* Input validation with red error messages for blank names, names that are too long, duplicate names (not case-sensitive) and a full table, guests who aren't on the list, a guest holding a grudge against themselves, and grudges that already exist.
* Display of the guest list and each guest's grudges.
* A recursive backtracking function that seats everyone at a round table so no enemies sit together.
* Every step of the search is recorded: each guest who sits down, each clash and each backtrack (a guest getting up).
* Step through the solution with **Back** and **Next**, with the table redrawn at every step.
* Description of each step, plus a step counter.
* Detects impossible solutions and tells the user when no seating works.

## Technologies Used

* Python 3
* Tkinter

## Installation and Running the Application

### Prerequisites

* Python 3

### Step 1: Clone the repository

git clone https://github.com/YOUR_USERNAME/CISC-102-Project-Dinner-Party-.git](https://github.com/abanZaman125/CISC-102-Project-Dinner-Party-.git
cd CISC-102-Project-Dinner-Party-.git

### Step 2: Run the application

python gui.py

### Step 3: Use the application

1. Type a guest's name and click **Add Guest**. Add 3 to 5 guests.
2. Enter two guests in **Guest** and **Hates**, then click **Add Grudge**. Repeat for as many grudges as you want. There is a max
3. Click **Submit Guests / Grudges**.
4. Use **Next** and **Back** to watch each guest sit down, clash or get up, until everyone is seated or no seating is possible.
5. To try a new party, close and reopen the application.

## Lessons Learned

* Backtracking = choose, explore, un-choose (`append`, recursive call, `pop`)
* Recording every step into a list and replaying it, instead of trying to pause the recursion
* List of dictionaries (one per step) keeps the order; a dictionary keyed by name would lose it
* Saving `table.copy()`: lists are mutable, so without copying every step showed the same table
* Returning `True`/`False` to stop at the first solution vs. the class template, which finds all of them
* `pass` vs `continue` inside a loop
* Round table: the last seat also has to be checked against seat 1
* Tkinter / event-driven GUIs: no `while` loops, each button runs a function once (similar to Java Swing)
* `global`, returning multiple values, `if __name__ == "__main__"`
* Separating logic and GUI into different files
* Validation functions that return error messages instead of printing them, so the GUI can display them
* Testing: unit tests with `assert`, boundary tests (0 grudges, max guests, max grudges), negative tests (blank/duplicate names, self-grudges), and a hand-traced example to check the step count
* Bugs found and fixed: unpacking `[]` into three variables, case-sensitive duplicate check, `.add()` on a list, a `print` after `return` that never ran, the guest loop asking for a 6th guest
* Steps grow quickly: going from 5 to 6 guests takes the worst case from 55 to 220 steps
* Used Git/GitHub commits for the first time

## Opportunities

* Reset button to start a new party without restarting
* Auto-play with a speed slider
* More guests, with a "skip to end" button for long searches
* Colours: highlight clashes in red, popped guests in another colour
* Show the call stack / decision tree beside the table
* "Beat the algorithm" mode where the user seats guests by hand first
* Smarter order (seat the most-hated guest first) and compare step counts
* Find all possible seatings, not just the first
* Remove guests or grudges after adding them
* Warn early about parties that can't work (e.g. someone hating 3 of 4 guests)
* Click guests to create grudges instead of typing
* Deploy online

## Wins

* Working backtracking solver that matches my hand trace step for step
* Replaying the solution with Back/Next
* Detecting and explaining impossible parties
* Input validation that catches bad input without crashing
* Clean split between logic and GUI
* First Python GUI, using what I knew from Java Swing
* Learning a lot of new concepts in one project

**Aban Zaman**

CISC-121 | Queen's University

## Acknowledgements

* [Bro Code: Python Tkinter Full Course for free](https://www.youtube.com/watch?v=TuLxsvK4svQ) — learning Tkinter windows, frames, labels, entries, buttons and the canvas
* [freeCodeCamp: Python Returns Multiple Values](https://www.freecodecamp.org/news/python-returns-multiple-values-how-to-return-a-tuple-list-dictionary/) — returning the final table and the list of steps from `solveParty`
* [Python Documentation: `__main__` — Top-level code environment](https://docs.python.org/3/library/__main__.html) — using `if __name__ == "__main__":` so the logic file doesn't run when imported
* [W3Schools: Python Global Keyword](https://www.w3schools.com/python/gloss_python_global_keyword.asp) — changing `currentStep` and `actionsList` inside functions

### Other References

* [Python Documentation: tkinter](https://docs.python.org/3/library/tkinter.html) — official Tkinter reference
* [TkDocs: Canvas](https://tkdocs.com/tutorial/canvas.html) — drawing the table and placing names with `create_rectangle` and `create_text`
* [TkDocs: The Grid Geometry Manager](https://tkdocs.com/tutorial/grid.html) — laying out the panels with `grid` and `pack`
* [Educative: How to disable an Entry widget in Tkinter](https://www.educative.io/answers/how-to-disable-an-entry-widget-in-tkinter) — locking inputs after submitting with `state="disabled"`
* [GeeksforGeeks: Backtracking Algorithms](https://www.geeksforgeeks.org/backtracking-algorithms/) — background on how backtracking works
* [Python Tutor](https://pythontutor.com/) — tracing variables and recursive calls step by step
* CISC-121 course materials — backtracking (N-Queens) lectures, the backtracking pseudocode template, and the Testing and Documentation lecture
* Claude (Anthropic) — AI assistant used for planning the project, explaining concepts, debugging, and generating parts of the GUI code
