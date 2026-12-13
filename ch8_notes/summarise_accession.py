def summarise(accession, seq):
    final_acc = accession.ljust(14)
    padded_seq = str(len(seq)).rjust(5)
    final_seq = f'{padded_seq} bp'
    final_joint = f'{final_acc}{final_seq}'
    return final_joint

print(summarise('NC_002728.1', 'ATGCCATTAGGC'))
print(summarise('AF017149.3', 'GGCATT'))
print(summarise('MN123456', ''))
print(summarise('X1', 'A' * 18234))

