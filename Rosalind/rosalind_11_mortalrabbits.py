import pyperclip
filepath = 'Rosalind/rosalind_11_mortalrabbits.txt'
with open(filepath) as f:
    month_figures = f.read().split()

n = int(month_figures[0])
m = int(month_figures[1])

def num_mortal_rabbits(month_generation, month_lifespan):
    rabbits_by_month = []
    for i in range(month_generation):
        month = i + 1
        if month <= 2:
            rabbits_by_month.append(1)
        elif month <= month_lifespan:
            rabbits_by_month.append(rabbits_by_month[i - 1] + rabbits_by_month[i - 2])
        elif month == (month_lifespan + 1):
            rabbits_by_month.append(rabbits_by_month[i - 1] + rabbits_by_month[i - 2] - 1)
        else:
            rabbits_by_month.append(rabbits_by_month[i - 1] + rabbits_by_month[i - 2] - rabbits_by_month[i- (month_lifespan + 1)])
    return rabbits_by_month

result = num_mortal_rabbits(n, m)
rabbit_pop = result[-1]

print(n, m)
print(result)
print(rabbit_pop)
pyperclip.copy(rabbit_pop)






