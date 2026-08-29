expences = [2500.0, 1700.50, 2800.0, 3030.20, 4150.0, 1700.30, 1050.20]

summ_exp = sum(expences)
avg_exp  = summ_exp/len(expences)
min_exp  = min(expences)
max_exp  = max(expences)

calc_exp = (min_exp, max_exp, summ_exp)

print(calc_exp)
