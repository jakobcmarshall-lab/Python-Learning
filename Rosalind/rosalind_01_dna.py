import pyperclip
filepath = 'Rosalind/rosalind_01_dna.txt'
with open(filepath) as f:
    seq = f.read()

def count_DNA_string(seq):
    count_A = seq.count('A')
    count_C = seq.count('C')
    count_G = seq.count('G')
    count_T = seq.count('T')
    counts = f'{count_A} {count_C} {count_G} {count_T}'
    return counts

print(count_DNA_string(seq))
pyperclip.copy(count_DNA_string(seq))
