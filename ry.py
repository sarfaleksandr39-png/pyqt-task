with open("26 (16).txt", "r") as f:
    q = f.readline()
    v = [int(i.strip()) for i in f.readlines()]

# Убираем дубликаты (одинаковые коробки не пригодятся) и сортируем по возрастанию
v = sorted(list(set(v)))

max_len = 0
max_smallest = 0

# Пробуем каждую коробку в качестве СТАРТОВОЙ (самой большой в матрешке)
# Идем с конца списка (от самых больших к меньшим)
for start_idx in range(len(v) - 1, -1, -1):
    current = v[start_idx]
    count = current % 2
    current_chain_len = 1
    last_inserted_box = current
    
    # Собираем матрешку вниз от этой коробки
    for i in range(start_idx - 1, -1, -1):
        if current - v[i] >= 7 and v[i] % 2 != count:
            current_chain_len += 1
            current = v[i]
            count = v[i] % 2
            last_inserted_box = v[i] # Запоминаем самую маленькую в ТЕКУЩЕЙ цепочке
            
    # Если текущая цепочка оказалась длиннее всех, что мы видели раньше
    if current_chain_len > max_len:
        max_len = current_chain_len
        max_smallest = last_inserted_box # Фиксируем её маленькую коробку
    # Если длина совпала с максимальной, выбираем ту, где маленькая коробка МАКСИМАЛЬНА
    elif current_chain_len == max_len:
        max_smallest = max(max_smallest, last_inserted_box)

print(max_len, max_smallest)