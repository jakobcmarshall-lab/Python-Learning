
def gc_fraction(seqs):
    gc_count = seqs.count('G') + seqs.count('C')
    gc_proportion = gc_count / len(seqs)
    return gc_proportion

def sort_by_gc(seqs):
    ordered = list(seqs)
    ordered.sort(key=gc_fraction, reverse=True)
    return ordered

seqs = ['AAAA', 'GCGC', 'ATGC', 'GGGC']
result = sort_by_gc(seqs)
print(result)
print(seqs)
assert seqs == ['AAAA', 'GCGC', 'ATGC', 'GGGC']





        