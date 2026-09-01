# SPLIT_WHOLE_SEQ = "руб"
# SPLIT_DECIMAL_SEQ = "коп"

# expences_str = input("Введите сумму трат в рублях: ").lower().strip()

# if not expences_str:
#     print("Некорректный формат суммы")
#     exit()

# if expences_str.count(SPLIT_WHOLE_SEQ) !=1:
#     print("Некорректный формат суммы")
#     exit()

# amount_whole, amount_decimal = expences_str.split(SPLIT_WHOLE_SEQ)

# amount_whole = amount_whole.strip()
# if amount_whole.isdigit():
#     amount_whole = int(amount_whole)
# else:
#     print("Некорректный формат суммы")
#     exit()

# amount_decimal = amount_decimal.strip()
# if amount_decimal:

#     if expences_str.count(SPLIT_DECIMAL_SEQ)!=1:
#         print("Некорректный формат суммы")
#         exit()

#     amount_decimal, amount_decimal_tail = amount_decimal.split(SPLIT_DECIMAL_SEQ)

#     amount_decimal_tail = amount_decimal_tail.strip()
#     if amount_decimal_tail:
#          print("Некорректный формат суммы")
#          exit()

#     amount_decimal = amount_decimal.strip()
#     if amount_decimal.isdigit():
#         amount_decimal = int(amount_decimal)
#         if amount_decimal > 99 or amount_decimal < 0:
#             print("Некорректный формат суммы")
#             exit()
#     else:
#         print("Некорректный формат суммы")
#         exit()

# else:
#     amount_decimal = 0

# print(f"{amount_whole}.{amount_decimal:02d} ₽")

menu_str = """
- Добавить расход
- Показать все расходы
- Показать сумму и средний расход
- Удалить расход по номеру
- Выход
"""
while True:
    print(menu_str)
    choice = input("Выберите пункт меню : ").strip().lower()

    match choice:
     case "выход":
          break
     case _:
          print("Неверный ввод! Введите другое значение")
    
