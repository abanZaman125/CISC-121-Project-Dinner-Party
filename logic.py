# INITIALIZE VARIABLES

## 'Global' variables
guestsList, tablesList, actionsList = [], [], []
grudgesDictionary = {}

## Used in adding guests loop
num_guests = 0
MAX_GUESTS = 5

## Used in adding grudges loop
maxGrudges = 0
numGrudges = 0

# FUNCTIONS
def findGuest(inputName, guestsList):
    """Used in adding-grudges-loop to check if a guest being added to a grudge exists in the 'guestsList' list."""
    for guest in guestsList:
        if guest.lower() == inputName.lower():
            return guest
    return None

def isValidGrudge(guestA, guestB, grudges):
    """Checks if given two guests are a valid grudge."""
    # findGuest returned None, and guest is not on the list
    if guestA is None or guestB is None:
        print("Both people need to be on the guest list.")
        return False
    elif guestA == guestB:
        print("A guest can't hold a grudge against themselves.")
        return False
    elif guestB in grudges[guestA]:
        # guestB already value for guestA key: already have a grudge
        print(f"{guestA} and {guestB} already have a grudge against each other.")
        return False
    return True

def record(actions, action, guest, table):
    """Records action of backtrack method - used for 'replaying' with UI."""
    ## Copy because table is a list [mutable]
    actions.append({"action": action, "guest": guest, "table": table.copy()})

def backtrack(table, actions, guests, grudges):
    """In-place function which returns True or False if a solution is found. Modifies table list and actions list (of dictionaries)."""
    ## Base case, reached from final node in branch solution
    if len(table) == len(guests): ## Everyone is seated
        return True

    for guest in guests:
        ## Already seated, skip, do not record
        if guest in table:
            continue

        ## grudges[guest] is list of guest's grudges
        ## If there's a grudge with the adjacent/most recently seated guest, skip, record
        if table[-1] in grudges[guest]:
            record(actions, "clash", guest, table)
            continue

        ## If on the last seat [e.g. we have 4 ppl at the table alrdy and 5 guests total, on 5th to-add guest]
        ## then we also check the grudge of the other adjacent guest [first in list].
        isLastSeat = len(table) == len(guests) - 1
        if isLastSeat and table[0] in grudges[guest]:
            record(actions, "clash", guest, table)
            continue

        ## Valid guest, add to table, and record action
        table.append(guest)
        record(actions, "seat", guest, table)

        ## Explore
        if backtrack(table, actions, guests, grudges):
            return True ## Popping Frames and returning True - solution found

        ## Undo/pop if called backtrack(s) do not work (since backtrack returns False, and if statement does not run)
        table.pop()
        record(actions, "pop", guest, table)

    return False # no one fits this seat, return False

def solveParty(guests, grudges):
    """Return tuple/multiple values (final table or None, list of actions [for replaying])."""
    actions = []
    table = [guests[0]] # seat the first guest so table[-1] check doesn't throw out of bounds error
    record(actions, "seat", guests[0], table) # record first guest being seated

    if backtrack(table, actions, guests, grudges):
        record(actions, "solved", None, table)
        return table, actions

    record(actions, "impossible", None, table)
    return None, actions

# ------------------------------------- MAIN CODE -------------------------------------
## Has to run directly [not ran when functions are imported]
if __name__ == "__main__":
    ## Not letting lower case names (Maya = maya) & removing leading/extra whitespaces
    while num_guests < MAX_GUESTS:
        print("TYPE 'QUIT' or 'quit' to stop adding guests")
        guestToAdd = input(f"Add guest # {num_guests + 1}: ").strip()

        if guestToAdd.lower() == "quit":
            break
        ## Avoid bug: input is lowered but actual name isn't, so lower name in list, too.
        elif guestToAdd.lower() in [guest.lower() for guest in guestsList]:
            print("Please add in a guest not already added [duplicate/lowercase considered].")
        elif guestToAdd == "":
            print("Please enter in a non empty string for a name.")
        elif len(guestToAdd) >= 12:
            print("Please enter in a name less than 12 characters.")
        else:
            guestsList.append(guestToAdd)
            print(f"Successfully added {guestToAdd} into guest list.")
            num_guests += 1

    if num_guests == MAX_GUESTS:
        print("Reached max number of guests, five, able to add!")

    print(f"List of guests: {guestsList}")

    ## Unique pairs formula = N(N-1) / 2
    maxGrudges = len(guestsList) * (len(guestsList) - 1) // 2

    ## Set every value to an empty list (could use set, but isValidGrudge detects duplicates already)
    for guest in guestsList:
        grudgesDictionary[guest] = list()

    # Adding grudges loop
    if len(guestsList) < 2:
        print("You need at least 2 guests to make a grudge.")
    else:
        while numGrudges < maxGrudges:
            print("TYPE 'QUIT' or 'quit' to stop adding grudges")
            firstGuest = input("First guest: ").strip()
            if firstGuest.lower() == "quit":
                break
            secondInput = input(f"Who does {firstGuest} hate? ").strip()
            if secondInput.lower() == "quit":
                break

            # After getting two guest names, we see if they are actual guests (in guests list)
            guestA = findGuest(firstGuest, guestsList)
            guestB = findGuest(secondInput, guestsList)

            if not isValidGrudge(guestA, guestB, grudgesDictionary):
                pass  # the function already printed what's wrong - 'pass' this iteration of loop
            else:
                # Grudge goes both ways, but also dictionaries don't allow for searching values by keys
                ## Example: grudges[Bob] = "Alice" => "Bob": ["Alice"]
                grudgesDictionary[guestA].append(guestB)
                grudgesDictionary[guestB].append(guestA)
                numGrudges += 1
                print(f"Added a grudge between {guestA} and {guestB}.")

        # Loop exited - check if max # of grudges reached (loop ended not by 'quit')
        if numGrudges == maxGrudges:
            print("Max number of grudges reached.")

        for guest in grudgesDictionary:
            print(f"{guest}: {grudgesDictionary[guest]}")

        print("NOW STARTING THE SOLVING OF THE GUESTS LIST AND GRUDGES")

        tablesList, actionsList = solveParty(guestsList, grudgesDictionary)
        if tablesList is None:
            print("No seating works.")
        else:
            print(f"Solved table: {tablesList}")

        for actionDict in actionsList:
            print(f"{actionDict['action']}, {actionDict['guest']}, {actionDict['table']}")
