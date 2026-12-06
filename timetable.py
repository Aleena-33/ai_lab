n = int(input("Enter number of classes: "))
classes = input("Enter class names: ").split()
students = {}
for c in classes:
    students[c] = input("Students in " + c + ": ").split()
times = input("Enter time slots: ").split()
rooms = input("Enter rooms: ").split()
schedule = {}
def solve(i):
    if i == n:
        return True
    c = classes[i]
    for t in times:
        for r in rooms:
            valid = True
            for x in schedule:
                if schedule[x][0] == t:
                    if schedule[x][1] == r or set(students[c]) & set(students[x]):
                        valid = False
                        break
            if valid:
                schedule[c] = (t, r)
                if solve(i + 1):
                    return True
                del schedule[c]
    return False
if solve(0):
    print("\nValid Timetable:")
    for c in schedule:
        print(c, "-", schedule[c][0], "-", schedule[c][1])
else:
    print("No valid timetable found")
