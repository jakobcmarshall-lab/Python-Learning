def count_mutations(mutations):
    mutations_dict = {}
    for gene, position in mutations:
        inner = mutations_dict.setdefault(gene, {})
        inner.setdefault(position, 0)
        inner[position] += 1
    return mutations_dict

print(count_mutations([('spike', 484), ('nsp12', 323), ('spike', 501), ('spike', 484), ('spike', 484)]))
print(count_mutations([]))
print(count_mutations([('N', 203), ('N', 203)]))
        

