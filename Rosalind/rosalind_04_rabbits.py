import pyperclip

with open(r'C:\Users\Admin\Downloads\rosalind_fib.txt') as f:
    values = f.read().split()
    months = int(values[0])
    litter = int(values[1])

def rabbit_pairs(months, litter):
    pairs = [1, 1]
    for i in range(2, months):
        pairs.append((pairs[i-2] * litter) + pairs[i-1])
    return pairs[months - 1]

number_pairs = rabbit_pairs(months, litter)
print(number_pairs)
pyperclip.copy(str(number_pairs))
        

    




