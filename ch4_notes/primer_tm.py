# Define DNA validity
def is_valid_dna(seq):
    for base in seq:
        if base not in 'ATGC':
            return False
    return True

# Define melting temperature
def melting_temp(seq):
    tm = 2 * (seq.count('A')+seq.count('T')) + 4 * (seq.count('G')+seq.count('C'))
    return tm

seq = input('Enter primer sequence: ').upper() # Ask for primer sequence

if is_valid_dna(seq):
    print('Tm = ' + str(melting_temp(seq)) + ' C')
else:
    print('Invalid Sequence')







        


        