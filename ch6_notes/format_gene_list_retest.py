def format_gene_list(genes):
    gene_list = ''
    for i in range(len(genes)):
        if i == 0 :
            gene_list +=  genes[i]
        elif i == len(genes) -1:
            gene_list += ' and ' + genes[i]
        else:
            gene_list += ', ' + genes[i]
    return gene_list

print(format_gene_list(['NiV-G', 'NiV-F', 'NiV-N', 'NiV-M']))
print(format_gene_list(['NiV-G', 'NiV-F']))
print(format_gene_list(['NiV-G']))
print(format_gene_list([]))