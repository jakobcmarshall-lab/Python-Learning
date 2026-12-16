import pyperclip
filepath = 'Rosalind/rosalind_10_ancestor.txt'
with open(filepath) as f:
    fasta = f.read()
fasta_lines = fasta.strip().splitlines()

def parse(fasta_lines):
    dna_strings = []
    accession = None
    sequence = ''
    for line in fasta_lines:
        if line.startswith('>'):
            if accession is not None:
                dna_strings.append(sequence)
            accession = line[1:]
            sequence = ''
        else:
            sequence += line
    if accession is not None:
        dna_strings.append(sequence)
    return dna_strings

dna_strings = parse(fasta_lines)

def get_consensus_profile(dna_strings):
    consensus_dict = {}
    consensus_string = ''
    for string in dna_strings:
        for i, base in enumerate(string):
            inner = consensus_dict.setdefault(i, [])
            inner.append(base)
    for base_list in consensus_dict.values():
        consensus_base = max(set(base_list), key=base_list.count)
        consensus_string += consensus_base
    profile_dict = {'A': [], 'C': [], 'G': [], 'T': []}
    for base_list in consensus_dict.values():
        profile_dict['A'].append(base_list.count('A'))
        profile_dict['C'].append(base_list.count('C'))
        profile_dict['G'].append(base_list.count('G'))
        profile_dict['T'].append(base_list.count('T'))
    return consensus_string, profile_dict


consensus_string, profile_dict = get_consensus_profile(dna_strings)

output = consensus_string + "\n"

for base, counts in profile_dict.items():
    numbers = " ".join(str(n) for n in counts)
    output += (f"{base}: {numbers}\n")

print(output)

pyperclip.copy(output)

