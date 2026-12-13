def base_counts(seq):
    base_counts_dict = {}
    for base in seq:
        base_counts_dict.setdefault(base, 0)
        base_counts_dict[base] += 1
    return base_counts_dict

def count_bases_per_seq(seqs):
    dict = {}
    for name, seq in seqs.items():
        dict[name] = base_counts(seq)
    return dict

seqs = {'NiV-G': 'ATGC', 'NiV-F': 'AAGG'}
result = count_bases_per_seq(seqs)
print(result)
print(result['NiV-F']['G'])
print(count_bases_per_seq({}))