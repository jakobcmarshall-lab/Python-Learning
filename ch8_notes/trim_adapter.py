def trim_adapter(seq, adapter):
    if seq.startswith(adapter) == True:
        seq_processed = seq[len(adapter):]
    else:
        seq_processed = seq
    return seq_processed

print(repr(trim_adapter('AGATCGGATGCCA', 'AGATCGG')))   # 'ATGCCA'
print(repr(trim_adapter('ATGCCA', 'AGATCGG')))          # 'ATGCCA'
print(repr(trim_adapter('AGATCGG', 'AGATCGG')))         # ''
print(repr(trim_adapter('', 'AGATCGG')))  