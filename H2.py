size = 5
queue = [None] * size
front = -1
rear = -1

def add_vehicle(vehicle):
    global front, rear
    
    if (rear + 1) % size == front:
        print("Toll Full - Vehicle Waiting")
        return
    
    if front == -1:
        front = 0
    
    rear = (rear + 1) % size
    queue[rear] = vehicle
    print(vehicle, "entered")

def remove_vehicle():
    global front, rear
    
    if front == -1:
        print("Toll Empty")
        return
    
    print(queue[front], "passed toll")
    queue[front] = None
    
    if front == rear:
        front = rear = -1
    else:
        front = (front + 1) % size

def display():
    print("Toll Queue:", queue)


add_vehicle("Car1")
add_vehicle("Car2")
add_vehicle("Car3")
add_vehicle("Car4")
add_vehicle("Car5")

remove_vehicle()
remove_vehicle()

add_vehicle("Car6")
add_vehicle("Car7")

display()