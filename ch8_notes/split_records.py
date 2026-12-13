text = '''
>NC_002728.1 Nipah virus, complete genome
atgcca
TTAGGC
>AF017149.3 Hendra virus
GGCATT
'''

def parse_header(line):
    line_clean = line.strip('\n').strip('>')
    header_dict = {}
    if not line.startswith('>'):
        return None
        
    space_index = line_clean.find(' ')

    if line_clean.find(' ') != -1:
        header_dict['accession'] = line_clean[:space_index]
        header_dict['description'] = line_clean[space_index +1:]
    else:
        header_dict['accession'] = line_clean[0:]
        header_dict['description'] = ''

    return header_dict

def clean_seq(raw):
    raw_upper = raw.upper()
    raw_upper_pure = ''
    for i in raw_upper:
        if i.isspace() is False:
            raw_upper_pure += i
    return raw_upper_pure

def split_records(text):
    gene_dict = {}
    accession = None
    sequence = ''

    for line in text.strip().splitlines():
        if line.startswith('>'):
            if accession is not None:
                gene_dict[accession] = clean_seq(sequence)
            accession = parse_header(line)['accession']
            sequence = ''
        else:
            sequence += line

    if accession is not None:
        gene_dict[accession] = clean_seq(sequence)
    return gene_dict
            
print(split_records(text))
            
        
