def reverse_seq(seq):
    sequence_reversed = ''
    for base in seq:
        sequence_reversed = base + sequence_reversed
    return sequence_reversed

def base_positions(seq, base):
    positions = []
    for i in range(len(seq)):
        if seq[i] == base:
            positions.append(i)
    return positions

def positions_of_each(seq):
    positions = {}
    for position, base in enumerate(seq):
        positions.setdefault(base, []).append(position)
    return positions
print(positions_of_each(''))

