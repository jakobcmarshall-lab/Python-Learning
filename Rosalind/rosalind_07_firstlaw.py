import pyperclip
#filepath = 'Rosalind/rosalind_07_firstlaw.txt'
#with open(filepath) as f: 
#    pop_integers = f.read().split()
#k = int(pop_integers[0])
#m = int(pop_integers[1])
#n = int(pop_integers[2])
k = 2
m = 2
n = 3

def probability_dominant(k, m, n):
    kk = ((k / (k + m + n))) * (((k - 1) / ((k - 1) + m + n)))
    km = ((k / (k + m + n))) * ((m / ((k - 1) + m + n)))
    kn = ((k / (k + m + n))) * ((n / ((k - 1) + m + n)))
    mk = ((m / (k + m + n))) * ((k / (k + (m - 1) + n)))
    mm = 0.75 * ((m / (k + m + n))) * (((m - 1) / (k + (m - 1) + n)))
    mn = 0.5 * ((m / (k + m + n))) * ((n / (k + (m - 1) + n)))
    nk = ((n / (k + m + n))) * ((k / ((k + m + (n - 1)))))
    nm = 0.5 * ((n / (k + m + n))) * ((m / (k + m + (n - 1))))
    probability = kk + km + kn + mk + mm + mn + nk + nm
    return probability

result = probability_dominant(k, m, n)
rounded_result = round(result, 5)
print(k, m, n)
print(rounded_result)
pyperclip.copy(rounded_result)
          





