def base_counts(seq):
    base_counts_dict = {}
    for base in seq:
        base_counts_dict.setdefault(base, 0)
        base_counts_dict[base] += 1
    return base_counts_dict

print(base_counts('ATGCGC'))
print(base_counts('AAAA'))
print(base_counts(''))
            