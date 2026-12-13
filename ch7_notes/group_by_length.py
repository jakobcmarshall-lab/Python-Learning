def group_by_length(seqs):
    groupings = {}
    for seq in seqs:
        groupings.setdefault(len(seq), [])
        groupings[len(seq)].append(seq)
    return groupings

print(group_by_length(['ATG', 'GCC', 'AT', 'TTAG']))
print(group_by_length(['ATG']))
print(group_by_length([]))

    