from func import fix_name, fix_phone, check_duplicate, delete_duplicate_contact
import csv

with open(r"phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)

for index, entry_string in enumerate(contacts_list):
    fix_name(entry_string)
    fix_phone(entry_string)
    contacts_list[index] = entry_string

count = 1
delete_list = []
for entry_string in contacts_list[1:]:
    count += 1
    for index, duplicate in enumerate(contacts_list[count:]):
        index = index + count
        if check_duplicate(entry_string, duplicate):
            delete_list.append(index)

delete_duplicate_contact(contacts_list, delete_list)

with open("phonebook.csv", "w", encoding="utf-8", newline="") as f:
  datawriter = csv.writer(f, delimiter=',')
  datawriter.writerows(contacts_list)