abbreviated_names = []

names = input("Enter the first and last name of your firends separated by a comma :")

for name in names:
    name_parts = name.split()
    print(name_parts)

    first_name = name_parts[0]
    last_name = name_parts[1]

    first_initial = first_name[0]
    last_initial = last_name[0]

    abbreviation = first_initial + '.' + last_initial + '.'
    abbreviated_names.append(abbreviation)