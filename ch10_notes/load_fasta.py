import os
filepath = r'C:\Users\Admin\OneDrive\Documents\Python-Learning\ch10_notes\sample.fasta'

def load_fasta(filepath):
    if os.path.exists(filepath) == False:
        return {}
    with open(filepath) as f:
        fasta = f.read()
    cleaned_fasta = fasta.strip().splitlines()
    records = {}
    accession = None
    sequence = ''
    for line in cleaned_fasta:
        if line.startswith('>'):
            if accession is not None:
                records[accession] = sequence.upper()
                accession = line[1:]
                sequence = ''
            else:
                accession = line[1:]
        else:
            sequence += line
    if accession is not None:
        records[accession] = sequence.upper()
    return records

records = load_fasta(filepath)
for accession, seq in records.items():
    print(accession, '->', seq)
print(len(records))
print(load_fasta('nope.fasta'))
