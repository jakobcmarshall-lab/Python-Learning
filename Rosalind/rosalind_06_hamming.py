import pyperclip

filepath = r'C:\Users\Admin\Downloads\rosalind_hamm.txt'
with open(filepath) as f:
    dna_strings = f.read()
    
string_lines = dna_strings.splitlines()
seq_a = string_lines[0]
seq_b = string_lines[1]

def hamming_distance(seq_a, seq_b):
    hamming = 0
    for i in range(len(seq_a)):
        if seq_a[i] != seq_b[i]:
            hamming += 1
    return hamming

result = hamming_distance(seq_a, seq_b)

print(result)

pyperclip.copy(result)








