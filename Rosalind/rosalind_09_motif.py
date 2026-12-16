import pyperclip
filepath = 'Rosalind/rosalind_09_motif.txt'
with open(filepath) as f:
    unclean_strings = f.read()
clean_strings = unclean_strings.strip().split()
string = clean_strings[0]
substring = clean_strings[1]

def find_motif(string, substring):
    locations = []
    final_locations = ''
    position = string.find(substring)
    while position != -1:
            locations.append(position + 1)
            position = string.find(substring, position + 1)
    for num in locations:
        final_locations += str(num) + ' '
    return final_locations

result = find_motif(string, substring)

print(result)
pyperclip.copy(result)






