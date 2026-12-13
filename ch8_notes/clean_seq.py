def clean_seq(raw):
    raw_upper = raw.upper()
    raw_upper_pure = ''
    for i in raw_upper:
        if i.isspace() is False:
            raw_upper_pure += i
    return raw_upper_pure

print(repr(clean_seq('   atg cc\n')))
print(repr(clean_seq('ATGN\ngc tt')))
print(repr(clean_seq('')))
    
