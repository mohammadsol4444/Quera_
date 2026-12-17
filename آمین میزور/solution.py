
def assign_tables(groups: dict[str, list[str]], tables_num: int):
    tables = {}
    collisions = []
    fibonacci = [0, 1]

    # ساخت دنباله فیبوناچی
    max_length = 0

    for members in groups.values():
        for name in members:
            max_length = max(max_length, len(name))

    for i in range(2, max_length + 1):
        fibonacci.append(fibonacci[i - 1] + fibonacci[i - 2])

    # محاسبه شماره میز تیم‌ها
    for team, members in groups.items():
        k = len(members)
        total_hash = 0

        for name in members:
            hash_value = 0

            for i in range(len(name)):
                hash_value += ord(name[i]) * fibonacci[i + 1]

            total_hash += hash_value

        table_number = (total_hash * k) % tables_num
        tables[team] = table_number

        # بررسی برخورد با تیم قبلی
        for previous_team in tables:
            if previous_team == team:
                break

            if tables[previous_team] == table_number:
                collisions.append((team, table_number, previous_team))

    return tables, collisions
