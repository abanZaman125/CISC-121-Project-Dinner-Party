"""Run this file to run the project."""
import tkinter as tk
from logic import solveParty, findGuest # non-UI code is separated in 'logic' script

# CONSTANTS
MAX_GUESTS = 5
MIN_GUESTS = 3 # a "round table" needs at least 3 people
MAX_NAME_LENGTH = 12
CANVAS_WIDTH = 500
CANVAS_HEIGHT = 400
# List of tuple-coordinates, seats in a clockwise order - so 1st person is at SEATS[0], 2nd person at SEATS[2], and so on...
SEATS = [(250, 50), (420, 150), (360, 340), (140, 340), (80, 150)]

# 'GLOBAL' VARIABLES
guestsList = [] # list of guest names
grudgesDictionary = {} # {"A": ["B", "C"]...}
actionsList = [] # recording steps from solving table/party
currentStep = 0 # which step of actionsList is on screen

def checkGuestName(name):
    """Returns error message for guest name inputs - returns None if there isn't an error."""
    if len(guestsList) >= MAX_GUESTS:
        return f"The table only fits {MAX_GUESTS} guests."
    if name == "":
        return "Please enter a name."
    if len(name) >= MAX_NAME_LENGTH:
        return f"Names must be a max of {MAX_NAME_LENGTH} characters."
    if name.lower() in [guest.lower() for guest in guestsList]:
        return f"{name} is already added."
    return None


def checkGrudge(guestA, guestB):
    """Return why grudge can't be added - returns None if grudge can be added/valid"""
    if guestA is None or guestB is None:
        return "Both people need to be on the guest list."
    if guestA == guestB:
        return "A guest can't hold a grudge against themselves."
    if guestB in grudgesDictionary[guestA]:
        return f"{guestA} and {guestB} already hate each other."
    return None


# UPDATING DISPLAY FUNCTIONS
def updateGuestDisplay():
    """Updating display showing guests. Shows each one on its own line."""
    if len(guestsList) > 0:
        guestListLabel.config(text="\n".join(guestsList))
    else:
        guestListLabel.config(text="(no guests yet)")


def updateGrudgeDisplay():
    """Show each guest and who they hate -> 'A: B, C'."""
    lines = []
    for guest in guestsList:
        enemies = grudgesDictionary[guest] # list of guest's enemies (value for guest key)
        if len(enemies) > 0:
            lines.append(f"{guest}: {enemies}")
        else:
            lines.append(f"{guest}: [no enemies]")

    if len(lines) > 0:
        grudgeListLabel.config(text="\n".join(lines))
    else:
        grudgeListLabel.config(text="(no grudges yet)")


def drawTable(table):
    """Redraw the table with each guest in table[i] at SEATS[i]"""
    canvas.delete("all") # delete the last step
    canvas.create_rectangle(170, 130, 330, 270) # create the table
    canvas.create_text(250, 200, text="Table") # text in the middle
    for i in range(len(table)):
        x, y = SEATS[i] # get x,y values from tuple and create text/seat
        canvas.create_text(x, y, text=table[i])


def describeStep(step):
    """ action, guest, and table, retrieved from actioList and made into sentence displayed on 'stepLabel'."""
    action = step["action"]
    guest = step["guest"]
    table = step["table"]
    if action == "seat":
        return f"{guest} sits in seat {len(table)}."
    if action == "clash":
        # The clash is with the last person seated, or (on the last seat) with seat 1
        if table[-1] in grudgesDictionary[guest]:
            enemy = table[-1]
        else:
            enemy = table[0]
        return f"{guest} can't sit (grudge) beside {enemy}."
    if action == "pop":
        return f"Dead end! {guest} gets up."
    if action == "solved":
        return "Everyone is seated."
    return "Every option failed: no seating/solution works for these guests & grudges."


def showStep():
    """Draw the current step and turn Back/Next on or off at the ends."""
    step = actionsList[currentStep]
    drawTable(step["table"])
    stepLabel.config(text=f"Step {currentStep + 1} of {len(actionsList)}: {describeStep(step)}")

    if currentStep > 0:
        backButton.config(state="normal")
    else:
        backButton.config(state="disabled")

    if currentStep < len(actionsList) - 1:
        nextButton.config(state="normal")
    else:
        nextButton.config(state="disabled")

# BUTTON FUNCTIONS
def addGuest(event=None):
    """Runs when 'Add Guest' is clicked"""
    name = guestEntry.get().strip() #remove whitespaces, like done in the original 'logic.py' code
    error = checkGuestName(name)

    if error is not None:
        guestErrorLabel.config(text=error)
        return

    guestsList.append(name)
    grudgesDictionary[name] = [] # every guest starts with no enemies
    guestErrorLabel.config(text="") # no error in Error Label/clear
    guestEntry.delete(0, "end") # clear the box for the next name
    updateGuestDisplay()
    updateGrudgeDisplay()


def addGrudge(event=None):
    """Runs when 'Add Grudge' is clicked."""

    # search if valid guests in guestsList
    guestA = findGuest(grudgeGuestEntry.get().strip(), guestsList)
    guestB = findGuest(grudgeHatesEntry.get().strip(), guestsList)
    error = checkGrudge(guestA, guestB)

    if error:
        grudgeErrorLabel.config(text=error)
        return

    grudgesDictionary[guestA].append(guestB) # a grudge goes both ways
    grudgesDictionary[guestB].append(guestA)
    grudgeErrorLabel.config(text="") #clear error labels and entries for all grudge elements
    grudgeGuestEntry.delete(0, "end")
    grudgeHatesEntry.delete(0, "end")
    updateGrudgeDisplay()


def submit():
    """Runs when submit button pressed: solve the party, disable inputs, and show step 1."""
    global actionsList
    global currentStep

    # Need at least 3 guests for a round table
    if len(guestsList) < MIN_GUESTS:
        stepLabel.config(text=f"Add at least {MIN_GUESTS} guests before submitting.")
        return

    # Solve the party -> returns the final table and the list of steps
    result = solveParty(guestsList, grudgesDictionary)
    finalTable = result[0]
    actionsList = result[1]
    currentStep = 0

    # Clear any text left in the input boxes
    guestEntry.delete(0, "end")
    grudgeGuestEntry.delete(0, "end")
    grudgeHatesEntry.delete(0, "end")

    # Clear old error messages
    guestErrorLabel.config(text="")
    grudgeErrorLabel.config(text="")

    # disable the inputs and buttons so the party can't change after solving
    guestEntry.config(state="disabled")
    addGuestButton.config(state="disabled")
    grudgeGuestEntry.config(state="disabled")
    grudgeHatesEntry.config(state="disabled")
    addGrudgeButton.config(state="disabled")
    submitButton.config(state="disabled")

    # Show the first step
    showStep()

def goBack():
    """show previous step"""
    global currentStep
    if currentStep > 0:
        currentStep -= 1
        showStep()


def goNext():
    """show next step"""
    global currentStep
    if currentStep < len(actionsList) - 1:
        currentStep += 1
        showStep()


# Window
root = tk.Tk() # the main window [like JFrame in java]
root.title("Learn Backtracking: Dinner Party")
root.resizable(False, False)

# Left column frame
leftColumn = tk.Frame(root, padx=10, pady=10) # hold the guest and grudge panels
leftColumn.grid(row=0, column=0, rowspan=2, sticky="n") # left side has 2 rows, stuck to the top

## Guest panel
guestFrame = tk.LabelFrame(leftColumn, text="Guest List", padx=10, pady=10) # panel with a title in its border
guestFrame.pack(fill="x", pady=(0, 10)) # stack it at the top, with a gap below

guestListLabel = tk.Label(guestFrame, text="(no guests yet)", justify="left",
                          anchor="nw", width=28, height=6, relief="sunken") # box listing the guests
guestListLabel.pack(fill="x") # stretch it to the panel's width

guestEntry = tk.Entry(guestFrame, width=30) # text field for typing a name
guestEntry.pack(pady=(10, 5)) # place it with space above and below
guestEntry.bind("<Return>", addGuest) # pressing Enter also adds the guest

addGuestButton = tk.Button(guestFrame, text="Add Guest", command=addGuest) # runs addGuest when clicked
addGuestButton.pack() # place it under the text field

guestErrorLabel = tk.Label(guestFrame, text="", fg="red", wraplength=220) # red error text, empty until needed
guestErrorLabel.pack() # place it under the button

## Grudge Panel
grudgeFrame = tk.LabelFrame(leftColumn, text="Grudges", padx=10, pady=10) # titled panel for grudges
grudgeFrame.pack(fill="x") # stack it under the guest panel

grudgeListLabel = tk.Label(grudgeFrame, text="(no grudges yet)", justify="left",
                           anchor="nw", width=28, height=6, relief="sunken") # box listing each guest's grudges
grudgeListLabel.pack(fill="x") # stretch it to the panel's width

grudgeInputs = tk.Frame(grudgeFrame) # small frame so the two inputs can use a grid
grudgeInputs.pack(pady=(10, 5)) # place it under the grudge list

tk.Label(grudgeInputs, text="Guest:").grid(row=0, column=0, sticky="e") # label for the first box
grudgeGuestEntry = tk.Entry(grudgeInputs, width=20) # who holds the grudge
grudgeGuestEntry.grid(row=0, column=1, pady=2) # beside its label
grudgeGuestEntry.bind("<Return>", addGrudge) # Enter adds the grudge

tk.Label(grudgeInputs, text="Hates:").grid(row=1, column=0, sticky="e") # label for the second box
grudgeHatesEntry = tk.Entry(grudgeInputs, width=20) # who they hate
grudgeHatesEntry.grid(row=1, column=1, pady=2) # beside its label, one row down
grudgeHatesEntry.bind("<Return>", addGrudge) # Enter adds the grudge

addGrudgeButton = tk.Button(grudgeFrame, text="Add Grudge", command=addGrudge) # runs addGrudge when clicked
addGrudgeButton.pack() # place it under the inputs

grudgeErrorLabel = tk.Label(grudgeFrame, text="", fg="red", wraplength=220) # red error text for grudges
grudgeErrorLabel.pack() # place it under the button

# Right column/frame for table
tableFrame = tk.Frame(root, padx=10, pady=10) # holds the submit button and table
tableFrame.grid(row=0, column=1) # top-right of the window

submitButton = tk.Button(tableFrame, text="Submit Guests / Grudges", command=submit) # solves the party
submitButton.pack(pady=(0, 10)) # top of the right side, with a gap below

canvas = tk.Canvas(tableFrame, width=CANVAS_WIDTH, height=CANVAS_HEIGHT,
                   bg="white", relief="sunken", bd=1) # drawing area for the table and names
canvas.pack() # place it under the submit button

# Playback Controls Frame
controlFrame = tk.Frame(root, padx=10, pady=10) # holds Back, Next and the step label
controlFrame.grid(row=1, column=1) # bottom-right of the window

buttonRow = tk.Frame(controlFrame) # small frame so the buttons sit side by side
buttonRow.pack() # place it at the top of the controls

backButton = tk.Button(buttonRow, text="< Back", width=10, command=goBack, state="disabled") # previous step
backButton.grid(row=0, column=0, padx=5) # left button
nextButton = tk.Button(buttonRow, text="Next >", width=10, command=goNext, state="disabled") # next step
nextButton.grid(row=0, column=1, padx=5) # right button

stepLabel = tk.Label(controlFrame, text="Add guests and grudges, then submit.",
                     width=60, relief="sunken", pady=5) # show the current step
stepLabel.pack(pady=(10, 0)) # under the buttons, with a gap above

root.mainloop() # open the window and wait for clicks
