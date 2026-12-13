import pyperclip
filepath = 'Rosalind/rosalind_05_gc.txt'
with open(filepath) as f:
    dna_strings = f.read()

string_lines = dna_strings.strip().splitlines()

def parse(string_lines):
    labelled_genes = {}
    accession = None
    sequence = ''
    for line in string_lines:
        if line.startswith('>'):
            if accession is not None:
                labelled_genes[accession] = sequence
            accession = line[1:]
            sequence = ''
        else:
            sequence += line
    if accession is not None:
        labelled_genes[accession] = sequence
    return labelled_genes

genes_dict = parse(string_lines)

def gc_count(seq):
    pct = ((seq.count('C') + seq.count('G')) / len(seq)) * 100
    return pct

def largest_gc_content(genes_dict):
    largest_gc_num = 0
    largest_gc_acc = ''
    for accession, seq in genes_dict.items():
        gc = gc_count(seq)
        if gc > largest_gc_num:
            largest_gc_num = gc_count(seq)
            largest_gc_acc = accession
    largest_gc = f'{largest_gc_acc}\n{largest_gc_num:.6f}'
    return largest_gc

gene_highest_gc = largest_gc_content(genes_dict)

print(gene_highest_gc)

pyperclip.copy(gene_highest_gc)



    

        
        














