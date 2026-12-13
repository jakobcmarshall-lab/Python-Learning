def gc_percent(seq):
    seq_length = len(seq)
    gc_num = seq.count('G') + seq.count('C')
    if gc_num == 0:
        gc_pct = 0.0
    else:
        gc_pct = round((gc_num / seq_length * 100), 1)
    gc_content_str = str(gc_pct) + '%'
    return gc_content_str

print(gc_percent('ATGC'))
print(gc_percent('GGCC'))
print(gc_percent('AAAT'))
print(gc_percent(''))
print(gc_percent('ATGCGCAT'))
