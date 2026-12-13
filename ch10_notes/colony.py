generations = 10

def colony(generations):
    colony_size = [1, 1, 1]
    for i in range(3, generations):
        colony_size.append(colony_size[i-3] + colony_size[i-1])
    return colony_size[-1]

print(colony(generations))