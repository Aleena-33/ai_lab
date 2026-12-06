n = int(input("Enter number of flights: "))
aircraft = input("Enter aircraft: ").split()
crew = input("Enter crew: ").split()
slots = input("Enter time slots: ").split()
maintenance = input("Aircraft under maintenance: ").split()
capacity = int(input("Enter airport capacity: "))
schedule = []
def solve(i):
    if i == n:
        return True
    for a in aircraft:
        for c in crew:
            for t in slots:
                count = sum(x[3] == t for x in schedule)
                if (a not in maintenance and
                    all(x[1] != a or x[3] != t for x in schedule) and
                    all(x[2] != c or x[3] != t for x in schedule) and
                    count < capacity):
                    schedule.append((i+1, a, c, t))
                    if solve(i+1):
                        return True
                    schedule.pop()
    return False
if solve(0):
    print("Final Schedule:")
    for x in schedule:
        print("Flight", x[0], "Aircraft:", x[1],
              "Crew:", x[2], "Time:", x[3])
else:
    print("No valid schedule found")
