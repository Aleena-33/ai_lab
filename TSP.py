n = int(input("Enter number of cities: "))
cities = input("Enter city names: ").split()
print("Enter distance matrix:")
dist = [list(map(int, input().split())) for i in range(n)]
def distance(t):
    return sum(dist[t[i]][t[(i+1)%n]] for i in range(n))
tour = list(range(n))
while True:
    best = distance(tour)
    new = tour.copy()
    for i in range(n):
        for j in range(i+1, n):
            temp = tour.copy()
            temp[i], temp[j] = temp[j], temp[i]
            if distance(temp) < best:
                best, new = distance(temp), temp
    if new == tour:
        break
    tour = new
print("Final Tour:")
print(" -> ".join(cities[i] for i in tour + [tour[0]]))
print("Total Distance:", distance(tour))