import pyperclip
filepath = 'Rosalind/rosalind_03_comp.txt'
with open(filepath) as f:
    dna_seq = f.read()

dna_seq = dna_seq.strip()

def reverse_complement(seq):
    reverse_comp = ''
    reverse_seq = reversed(seq)
    for base in reverse_seq:
        if base == 'A':
            reverse_comp += 'T'
        elif base == 'T':
            reverse_comp += 'A'
        elif base == 'C':
            reverse_comp += 'G'
        elif base == 'G':
            reverse_comp += 'C'
    return reverse_comp
         
rev_comp = reverse_complement(dna_seq)
    
print(rev_comp)
pyperclip.copy(rev_comp)