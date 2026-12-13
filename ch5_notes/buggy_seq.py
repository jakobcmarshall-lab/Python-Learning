import logging
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')
logging.disable(logging.CRITICAL)

def count_codons(seq):
    codons = len(seq) // 3
    assert isinstance(codons, int), 'count_codons should return an int, got ' + str(codons)
    return codons

def gc_percent(seq):
    if len(seq) == 0:
        raise ValueError('Cannot compute GC% of an empty sequence')
    gc = seq.count('G') + seq.count('C')
    gcpt = gc / len(seq) * 100
    assert 0 <= gcpt <= 100, 'gc_percent should be between 0 and 100, got ' + str(gcpt)
    return gcpt

def first_codon(seq):
    fc = seq[0:3]
    assert len(fc) == 3, 'length of first codon should be 3, here it is ' + str(len(fc)) 
    return fc

for seq in ['ATGCGCATG', 'ATGCG', '']:
    logging.debug('seq=' + seq + ' len=' + str(len(seq)))
    try:
        print(seq, count_codons(seq), gc_percent(seq), first_codon(seq))
    except ValueError as err:
        print(seq, 'skipped:', err)
    
