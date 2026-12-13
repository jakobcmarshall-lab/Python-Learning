import pyperclip
filepath = 'Rosalind/rosalind_02_transcrib.txt'
with open(filepath) as f:
    dna_seq = f.read()

dna_seq = dna_seq.strip()

def transcription(dna_seq):
    rna_seq = dna_seq.replace('T', 'U')
    return rna_seq

rna = transcription(dna_seq)

print(rna)
pyperclip.copy(rna)


