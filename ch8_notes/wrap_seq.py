def wrap_seq(seq, width):
    lines = []
    for i in range(0, len(seq), width):
       lines.append(seq[i:i + width])
    joined_lines = '\n'.join(lines)
    return joined_lines

print(wrap_seq('ATGCCATTAGGC', 5))
print('---')
print(wrap_seq('ATGCCA', 3))
print('---')
print(repr(wrap_seq('ATGCCA', 3)))
print(repr(wrap_seq('ATG', 10)))
print(repr(wrap_seq('', 4)))
    

