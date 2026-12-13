
def format_gene_list(genes):
    result = ''
    for i in range(len(genes)):
        if i == 0:
            result += genes[i]
        elif i == len(genes) -1:
            result += ' and ' + genes[i]
        else:
            result += ', ' + genes[i]  

    return result

print(format_gene_list(['NiV-G', 'NiV-F', 'NiV-N', 'NiV-M']))
print(format_gene_list(['NiV-G', 'NiV-F']))
print(format_gene_list(['NiV-G']))
print(format_gene_list([]))