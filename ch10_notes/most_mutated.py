def most_mutated(groups):
    longest_list = []
    most_mutated = None
    for gene, positions in groups.items():
        if len(positions) > len(longest_list):
            longest_list = positions
            most_mutated = gene

    return most_mutated

print(most_mutated({'spike': [484, 501, 452], 'nsp12': [323], 'N': [203, 204]}))
print(most_mutated({'N': [203]}))
print(most_mutated({}))