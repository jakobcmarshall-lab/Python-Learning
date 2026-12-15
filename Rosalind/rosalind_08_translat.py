import pyperclip

filepath = 'Rosalind/rosalind_08_translat.txt'
with open(filepath) as f:
    rna_string_messy = f.read()
    rna_string = rna_string_messy.strip()

codon_table = {'UUU': 'F', 'UUC': 'F', 'UUA': 'L', 'UUG': 'L', 'UCU': 'S', 'UCC': 'S', 'UCA': 'S', 'UCG': 'S', 'UAU': 'Y', 'UAC': 'Y',
               'UAA': 'Stop', 'UAG': 'Stop', 'UGA': 'Stop', 'UGU': 'C', 'UGC': 'C', 'UGG': 'W', 'CUU': 'L', 'CUC': 'L', 'CUA': 'L', 'CUG': 'L',
               'CCU': 'P', 'CCC': 'P', 'CCA': 'P', 'CCG': 'P', 'CAU': 'H', 'CAC': 'H', 'CAA': 'Q', 'CAG': 'Q', 'CGU': 'R', 'CGC': 'R', 'CGA': 'R', 'CGG': 'R',
               'AUU': 'I', 'AUC': 'I', 'AUA': 'I', 'AUG': 'M', 'ACU': 'T', 'ACC': 'T', 'ACA': 'T', 'ACG': 'T', 'AAU': 'N', 'AAC': 'N', 'AAA': 'K', 'AAG': 'K',
               'AGU': 'S', 'AGC': 'S', 'AGA': 'R', 'AGG': 'R', 'GUU': 'V', 'GUC': 'V', 'GUA': 'V', 'GUG': 'V', 'GCU': 'A', 'GCC': 'A', 'GCA': 'A', 'GCG': 'A',
               'GAU': 'D', 'GAC': 'D', 'GAA': 'E', 'GAG': 'E', 'GGU': 'G', 'GGC': 'G', 'GGA': 'G', 'GGG': 'G'}

def translation(rna_string, codon_table):
    codons = []
    protein_string = ''
    for base in range(0, len(rna_string), 3):
        codons.append(rna_string[base:base+3])
    for codon in codons:
        protein_string += codon_table[codon]
    protein_string_clean = protein_string.replace('Stop', '')
    return protein_string_clean

result = translation(rna_string, codon_table)

print(result)
pyperclip.copy(result)


        


    
