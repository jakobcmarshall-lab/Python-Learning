def complement(base):
    if base == 'T':
        return 'A'
    elif base == 'A':
        return 'T'
    elif base == 'G':
        return 'C'
    elif base == 'C':
        return 'G'

def reverse_complement(seq):
    rev_comp = ''
    for base in seq:
         rev_comp = complement(base) + rev_comp
    return rev_comp


print('ATGC', reverse_complement('ATGC'), sep=' -> ')




