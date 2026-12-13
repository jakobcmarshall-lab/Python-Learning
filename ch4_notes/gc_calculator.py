# Define gc_content
def gc_content(seq):
    try:
        gc = seq.count('G') + seq.count('C')
        return gc / len(seq)
    except ZeroDivisionError:
        return None

print(gc_content('ATGCGC'))
print(gc_content('AAAATTTT'))
print(gc_content(''))