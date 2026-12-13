def mutation_positions(seq_a, seq_b):
    differ = []
    for i, base in enumerate(seq_a):
        if seq_a[i] != seq_b[i]:
            differ.append(i)
    return differ

print(mutation_positions('ATGC', 'ATGC'))
print(mutation_positions('ATGC', 'ATCC'))
print(mutation_positions('AAAA', 'TTTT'))
print(mutation_positions('ATGCGC', 'ATGAGA'))