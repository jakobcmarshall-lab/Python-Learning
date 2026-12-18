import pyperclip
filepath = 'Rosalind/rosalind_13_expoffspring.txt'
with open(filepath) as f:
    couples_count_raw = f.read()

couples_count_str = couples_count_raw.strip().split()
couples_count_int = []

for count in couples_count_str:
    couples_count_int.append(int(count))

exp_AA_AA = 2.0
exp_AA_Aa = 2.0
exp_AA_aa = 2.0
exp_Aa_Aa = 1.5
exp_Aa_aa = 1.0
exp_aa_aa = 0.0

total_exp = ((couples_count_int[0] * exp_AA_AA) + (couples_count_int[1] * exp_AA_Aa) + (couples_count_int[2] * exp_AA_aa) + (couples_count_int[3] * exp_Aa_Aa) + (couples_count_int[4] * exp_Aa_aa) + (couples_count_int[5] * exp_aa_aa))

print(total_exp)
pyperclip.copy(total_exp)


