import re


def fix_name(element):
    """
    Принимает список. Сортирует первые 3 элемента.
    Возвращает отсортированный список.
    """
    fio = " ".join(element[:3]).split(" ")
    element[0] = fio[0]
    element[1] = fio[1]
    element[2] = fio[2]
    return element


def fix_phone(element):
    """
    Принимает список. Корректирует телефонный номер.
    Возвращает скорректированный список.
    """
    pattern = r"(\+7|8)\s*\(*(\d{3})\)*[-\s]*(\d{3})[-\s]*(\d{2})[-\s]*(\d{2})(\s*)\(*(\w*\.*)\s*(\d*)\)*"
    subst = r"+7(\2)\3-\4-\5\6\7\8"
    result = re.sub(pattern, subst, element[5])
    element[5] = result
    return element


def copy_information(element, element_duplicate):
    """
    Принимает два списка. Копирует информацию в первый список.
    """
    for i in range(len(element)):
        if element[i] == "":
            element[i] = element_duplicate[i]
    return


def check_duplicate(element, element_duplicate):
    """
    Принимает два списка. Проверяет на дубликат.
    Возвращает True, если обнаружен будликат. Иначе, False.
    """
    if element[0] == element_duplicate[0] and element[1] == element_duplicate[1]:
        copy_information(element, element_duplicate)
        return True
    else:
        return False


def delete_duplicate_contact(contacts_list, delete_list):
    """
    Удаляет элемент из списка, начиная с конца
    """
    for i in reversed(delete_list):
        del contacts_list[i]
    return