import pyperclip

with open(r'C:\Users\Admin\Downloads\rosalind_rna.txt') as f:
    dna_seq = f.read()

dna_seq = dna_seq.strip()

def transcription(dna_seq):
    rna_seq = dna_seq.replace('T', 'U')
    return rna_seq

rna = transcription(dna_seq)

print(rna)
pyperclip.copy(rna)


