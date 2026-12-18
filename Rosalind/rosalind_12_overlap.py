import pyperclip
filepath = 'Rosalind/rosalind_12_overlap.txt'
with open(filepath) as f:
    fasta = f.read()
fasta_lines = fasta.strip().splitlines()

def parse(fasta_lines):
    dna_strings = {}
    accession = None
    sequence = ''
    for line in fasta_lines:
        if line.startswith('>'):
            if accession is not None:
                dna_strings[accession] = sequence
            accession = line[1:]
            sequence = ''
        else:
            sequence += line
    if accession is not None:
        dna_strings[accession] = sequence
    return dna_strings

dna_strings = parse(fasta_lines)
k = 3

def prefix_suffix_dicts(dna_strings, k):
    prefixes_dict = {}
    suffixes_dict = {}
    for acc, seq in dna_strings.items():
        prefixes_dict[acc] = seq[:k]
        suffixes_dict[acc] = seq[-k:]
    return prefixes_dict, suffixes_dict

prefixes_dict = prefix_suffix_dicts(dna_strings, k)[0]
suffixes_dict = prefix_suffix_dicts(dna_strings, k)[1]

def form_adjacencies(prefixes_dict, suffixes_dict):
    adjacent_list = []
    for acc_suff, suff in suffixes_dict.items():
        for acc_pref, pref in prefixes_dict.items():
                if acc_pref != acc_suff:
                    if pref == suff:
                        adjacent_list.append((acc_suff, acc_pref))
    return adjacent_list

adjacency_list = form_adjacencies(prefixes_dict, suffixes_dict)

output = ''
for adjacency in adjacency_list:
    output += (f"{adjacency[0]} {adjacency[1]}\n")

#print(output)
#pyperclip.copy(output)
print(prefixes_dict)

            
