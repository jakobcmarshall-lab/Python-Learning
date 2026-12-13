def group_by_gene(mutations):
    gene_groups = {}
    for gene, position in mutations:
        gene_groups.setdefault(gene, []).append(position)
    return gene_groups



print(group_by_gene([('spike', 484), ('nsp12', 323), ('spike', 501), ('spike', 452)]))
print(group_by_gene([]))
print(group_by_gene([('N', 203)]))


