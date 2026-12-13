seqs = {'NiV-G': 'ATGCGC', 'NiV-F': 'ATG', 'NiV-N': 'ATGCGCAA'}

def total_length(seqs):
    lengths = 0
    for gene, seq in seqs.items():
        lengths += len(seq)
    return lengths

def gene_lengths(seqs):
    gen_len = {}
    for gene, seq in seqs.items():
        gen_len[gene] = len(seq)
    return gen_len

def has_base(seqs, base):
    genes_have_base = []
    for gene, seq in seqs.items():
        if base in seq:
            genes_have_base.append(gene)
    return genes_have_base

def longest_gene(seqs):
    longest_seq = ''
    longest_gene = ''
    for gene, seq in seqs.items():
        if len(seq) > len(longest_seq):
            longest_seq = seq
            longest_gene = gene
    return longest_gene

def invert_lengths(seqs):
    inv_leng = {}
    for gene, seq in seqs.items():
        inv_leng[len(seq)] = gene
    return inv_leng  

print(invert_lengths(seqs))      
    





