SPLIT_WHOLE_SEQ = "руб"
SPLIT_DECIMAL_SEQ = "коп"
ERROR_INPUT_EXPENCE   = "Некорректный формат суммы"
MENU = """
- Добавить расход
- Показать все расходы
- Показать сумму и средний расход
- Удалить расход по номеру
- Выход
"""

def get_amount_whole(amount_str: str):  
    """
    calculate whole part
    """
    return int(amount_str) if amount_str and amount_str.isdigit() else None

def get_amount_decimal(amount_str: str):
    """
    calculate decimal part
    """
    if amount_str.count(SPLIT_DECIMAL_SEQ)!=1:
        return None

    amount, amount_decimal_tail = amount_str.split(SPLIT_DECIMAL_SEQ)
    amount_decimal_tail = amount_decimal_tail.strip()
    if amount_decimal_tail:
        return None

    amount = amount.strip()
    return int(amount) if amount and amount.isdigit() else None


def input_expence(text_input :str) -> tuple[str, int, int]:
    """
    Ввод суммы расходов
    """
    expences_str = input(text_input).lower().strip()
    
    # validate commom :
    if not expences_str:
        return ERROR_INPUT_EXPENCE, 0, 0
    
    if expences_str.count(SPLIT_WHOLE_SEQ) !=1:
        return ERROR_INPUT_EXPENCE, 0, 0

    amount_whole, amount_decimal = expences_str.split(SPLIT_WHOLE_SEQ)

    # validate amount_whole :
    amount_whole = get_amount_whole(amount_whole.strip())
    if amount_whole is None:
        return ERROR_INPUT_EXPENCE, 0, 0

    # validate amount_decimal :
    if amount_decimal.strip() == "":
        amount_decimal = 0
    else:
        amount_decimal = get_amount_decimal(amount_decimal)
    
    if amount_decimal is None:
         return ERROR_INPUT_EXPENCE, 0, 0   

    return "", int(amount_whole), int(amount_decimal)

def add_expense(exp_list :list[float], value: float):
    """
    добавляет расход
    """
    exp_list.append(value)

def delete_expense(exp_list :list[float], index :int) -> bool :
    """
    удалить расход
    """
    if 0 <= index < len(exp_list):
        del exp_list [index]
        return True
    else:
        return False

def get_total(exp_list :list[float]):
    """
    возвращает сумму
    """
    return sum(exp_list)

def get_average(exp_list :list[float]):
    """
    возвращает средний расход
    """
    len_exp = len(exp_list)
    return sum(exp_list)/len(exp_list) if len_exp > 0 else 0

def print_report(exp_list :list[float]):
    """
    печатает отчёт
    """
    for expense in exp_list:
        print (f"{expense:.2f} ₽")


expenses :list[float] = list()
while True:
    print(MENU)
    choice = input("Выберите пункт меню : ").strip().lower()

    match choice:
        case  "добавить расход":
            err, expence_whole, expence_decimal = input_expence("Введите сумму трат в рублях: ")
            if err:
                print(err)
                continue
            else:
                add_expense(expenses, float(f"{expence_whole}.{expence_decimal}"))
                print(f"Добавлен расход {expence_whole}.{expence_decimal:02d} ₽")

        case "показать все расходы":
            print_report(expenses)

        case "показать сумму и средний расход":
            print(get_total(expenses), get_average(expenses))

        case "удалить расход по номеру":
            idx = int(input("Введите номер индекса для удаления: "))    
            if delete_expense(expenses, idx):
                print("Удалена запись о расходе")
            else:
                print("Ошибка: индекс не найден")
          
        case "выход":
            break
        case _:
            print("Пункт меню не найден! Введите другое значение")
            continue
    
