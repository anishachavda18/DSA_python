back_stack = []
forward_stack = []
current = None

def visit(place):
    global current
    if current is not None:
        back_stack.append(current)
    current = place
    forward_stack.clear()
    print("Visited:", current)

def back():
    global current
    if not back_stack:
        print("No back history")
        return
    forward_stack.append(current)
    current = back_stack.pop()
    print("Back to:", current)

def forward():
    global current
    if not forward_stack:
        print("No forward history")
        return
    back_stack.append(current)
    current = forward_stack.pop()
    print("Forward to:", current)

def display():
    print("Current:", current)
    print("Back Stack:", back_stack)
    print("Forward Stack:", forward_stack)


visit("Home")
visit("Hill")
visit("River")

back()
back()

forward()

visit("Forest")

display()