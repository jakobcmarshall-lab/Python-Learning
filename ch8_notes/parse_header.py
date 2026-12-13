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

print(parse_header('>NC_002728.1 Nipah virus, complete genome\n'))
print(parse_header('>AF017149.3 Hendra virus'))
print(parse_header('>MN123456'))
print(parse_header('ATGCCA'))