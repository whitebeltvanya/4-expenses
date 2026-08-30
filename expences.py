SPLIT_WHOLE_SEQ = "руб"
SPLIT_DECIMAL_SEQ = "коп"

expences_str = input("Введите сумму трат в рублях: ").lower().strip()

if not expences_str:
    print("Некорректный формат суммы")
    exit()

if expences_str.find(SPLIT_WHOLE_SEQ) != -1:
    amount_whole, amount_decimal = expences_str.split(SPLIT_WHOLE_SEQ)
else:
    print("Некорректный формат суммы")
    exit()

if not amount_whole and not amount_decimal:
    print("Некорректный формат суммы")
    exit()

amount_whole = amount_whole.strip()
if amount_whole.isdigit():
    amount_whole = int(amount_whole)
elif not amount_whole:
    amount_whole = 0
else:
    print("Некорректный формат суммы")
    exit()

amount_decimal = amount_decimal.strip()
if expences_str.find(SPLIT_DECIMAL_SEQ) != -1:
    amount_decimal, _ = amount_decimal.split(SPLIT_DECIMAL_SEQ)
    amount_decimal = amount_decimal.strip()

if amount_decimal.isdigit():
    amount_decimal = int(amount_decimal)
elif not amount_decimal:
    amount_decimal = 0
else:
    print("Некорректный формат суммы")
    exit()

print(f"{amount_whole}.{amount_decimal:02d} ₽")
