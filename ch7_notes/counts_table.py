counts = {'A': 12, 'T': 3, 'G': 7, 'C':1}
table = {'ATG': 'Met', 'GCC':'Ala', 'TTA': 'Leu'}

def filter_counts(counts, minimum):
    above_min_counts = {}
    for base, num in count.items():
        if num >= minimum:
            above_min_counts[base] = num
    return above_min_counts

 
def most_common(counts):
    often_base = ''
    often_count = 0
    for base, count in counts.items():
        if count > often_count:
            often_count = count
            often_base = base
    return often_base

def merge_counts(a, b):
    merged = dict(a)
    for base, count in b.items():
        merged[base] = merged.get(base, 0) + count
    return merged

def translate(seq, table):
    translation = []
    for i in range(0, len(seq), 3):
        codon = seq[i:i+3]
        translation.append(table.get(codon, '?'))
    return translation
                        
print(translate('ATGGCCTTA', table))
print(translate('ATGAAA', table))
print(translate('', table))


