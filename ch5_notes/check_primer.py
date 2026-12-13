def check_primer(seq):
    if len(seq) == 0:
        raise Exception('Sequence is empty.')
    for base in seq:
            if base not in 'ATGC':
                raise Exception('Invalid base: ' + str(base))
    if len(seq) < 18:
        raise Exception('Too short: ' + str(len(seq)) + ' bases')
    else:
        tm = 2 * (seq.count('A') + seq.count('T')) + 4 * (seq.count('G') + seq.count('C'))
        return('Tm = ' + str(tm) + ' C')

try:
    print(check_primer('ATGCGCATGCGCATGCGC'))
except Exception as err:
        print('Rejected: ' + str(err))

try:    
    print(check_primer(''))
except Exception as err:
        print('Rejected: ' + str(err))

try:
    print(check_primer('ATGXGCATGCGGCC'))
except Exception as err:
        print('Rejected: ' + str(err))
        
           

    