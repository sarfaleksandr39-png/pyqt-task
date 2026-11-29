#ячейки и блоки
with open("26 (3).txt") as f:
    lines = [line.strip() for line in f if line.strip()]

n = int(lines[0])
sizes = [int(x) for x in lines[1:1 + n]]
sizes.sort()
total = []

while sizes:
    w = []
    d = sizes[0]
    f = ''
    w.append(d)
    for i in range(1, len(sizes)):
        f = sizes[i]
        if f - d >= 7:
            w.append(f)
            d = f
    total.append(w)
    for j in w:
        sizes.remove(j)

print(len(total))
print(len(total[0]))




#время заказы бэкап
with open("26 (4).txt") as f:
    lines = [line.strip().split() for line in f]
    lines1 = int(lines[0][0])
    lines2 = int(lines[0][1])
    lines3 = lines[1:]

c = sorted(lines3, key=lambda x: x[0])
a = dict()
for i in c:
    if i[1] in a:
        a[i[1]].append(int(i[2]))
    else:
        a[i[1]] = [int(i[2])]
first = 0
r = 0
for q, w in a.items():
    f = sum(w)
    if f > first:
        first = f
        r = q

backup = []
maxi = lines2
h = 0
for k in c:
    s = k[0].split(":")
    time = int(s[0]) * 3600 + int(s[1]) * 60 + int(s[2])
    if time >= 43200:
        break
    s = int(k[2])
    if h + s > maxi:
        backup.append(h)
        h = 0
    h += s      
l = sorted(backup)
print(r)
print(l[-1] + l[-2])


#поле с точками светлыми темными
with open("26 (5).txt") as f:
    lines = [line.strip().split() for line in f]
    main = lines[1:]

df = [[' ' for j in range(480)] for i in range(640)]

for i in main:
    df[int(i[0]) - 1][int(i[1]) - 1] = '1'

a = dict()

for y, j in enumerate(df):
    d = (''.join(j)).split()
    g = max(list(map(len, d)))
    a[y + 1] = g
d = 0
w = 0
for k, m in a.items():
    if d <= m:
        d = m
        w = k
print(w, d)



#МФЦ
with open("26 (7).txt", "r") as f:
    # Считываем количество окон K и количество граждан N
    K = int(f.readline().strip())
    N = int(f.readline().strip())
    
    # Считываем заявки, сразу переводя их в числа (инты)
    requests = []
    for line in f:
        if line.strip():
            requests.append(list(map(int, line.split())))

# 1. Сортируем заявки по времени начала (и по времени окончания при совпадении)
requests.sort()

# Массив для отслеживания времени освобождения каждого из K окон
# Изначально все окна свободны (0-я минута)
windows = [0] * K

total_citizens = 0   # Количество обслуженных граждан
last_window_idx = 0  # Номер окна последнего принятого гражданина

# 2. Моделируем очередь
for start, end in requests:
    for i in range(K):
        # Новый посетитель заходит, если время начала СТРОГО БОЛЬШЕ времени окончания предыдущего
        # (по условию: "начиная со следующей минуты после завершения")
        if start > windows[i]:
            windows[i] = end
            total_citizens += 1
            last_window_idx = i + 1  # Фиксируем номер окна в момент входа (номер = индекс + 1)
            break  # Посетитель занял окно, переходим к следующему человеку

# Выводим ответ: сначала количество граждан, затем номер окна
print(total_citizens, last_window_idx)


with open("26 (9).txt", "r") as f:
    v = [i.strip().split() for i in f.readlines()]

q = []
for k in v[2:]:
    q.append([int(k[0]), int(k[1])])

q.sort()

w = [-1] * 210  #кол-во кабинок камер мест и прочего

start = 0
total = 0

for j in q:
    for h in range(len(w)):
        if j[0] > w[h]:
            w[h] = j[1]
            start = h + 1
            total += 1
            break

print(total, start)



# =========================================================================
# ТИП: АЛГОРИТМ ДЖОНСОНА (Две последовательные операции / Транспортер)
# Шаблон кода для экзаменационной папки прототипов
# =========================================================================

with open("26 (10).txt", "r") as f:
    N = int(f.readline())
    
    all_times = []
    # 1. Сохраняем каждое число отдельно, привязывая к нему тип операции и ID детали
    for i in range(1, N + 1):
        op1, op2 = map(int, f.readline().split())
        all_times.append((op1, 'left', i))   # Первая операция (идет в начало ленты)
        all_times.append((op2, 'right', i))  # Вторая операция (идет в конец ленты)

# 2. Сортируем абсолютно все числа по возрастанию
all_times.sort()

# Создаем ленту/расписание для N деталей
tape = [0] * N
left_idx = 0       # Указатель на первое свободное место слева
right_idx = N - 1  # Указатель на первое свободное место справа

used_details = set()  # Множество для быстрого отслеживания использованных деталей
last_detail = -1      # Переменная для фиксации последней обработанной детали

# 3. Пошаговая расстановка деталей по местам
for time, position, detail_id in all_times:
    # Если деталь уже заняла свое место, ее второе число просто игнорируем
    if detail_id in used_details:
        continue
    
    # Ставим деталь в зависимости от того, в каком столбце был минимум
    if position == 'left':
        tape[left_idx] = detail_id
        left_idx += 1
    else:
        tape[right_idx] = detail_id
        right_idx -= 1
        
    used_details.add(detail_id)
    last_detail = detail_id  # Тот, кто запишется последним — наш финальный ответ

# 4. Сбор ответов
# Номер последней детали — это last_detail
# Количество деталей до нее — это ее индекс в итоговой ленте
cnt_before = tape.index(last_detail)

print(last_detail, cnt_before)



#участки и тракторы

with open("26 (11).txt", "r") as f:
    v = [i.strip() for i in f.readlines()]

#делим файл на группы
q = v[0].split()
w = v[1:int(q[0]) + 1]
e = v[len(w) + 1:]

#в кортежах мощности и стоимости все переделываем в цифры также ниже фильтруем сначала по стоимости от мен к бол потом по мощности наоборот
m = []
for i in e:
    u = i.split()
    m.append([int(u[0]), int(u[1])])

a = sorted(m, key=lambda x: (x[1], -x[0]))

#чтобы не делать миллионы вхождений отберем только наилучшие модели для этого создаем список нулей и заполняем его лучшими значениями по индексам
best = [0] * 1001
for p in range(1, 1001):
    for r in a:
        if r[0] >= p:
            best[p] = r
            break

#пробегаемся по наилучшим решениям с первого индекса и при совпадении отбираем макс сумму и маск мощность
count = 0
maxi = 0
for k in w:
    j = best[int(k)]
    count += j[1]
    maxi = max(maxi, j[0])


print(count, maxi)




#Задачи на проданные и не проданные вещи по артикулу

with open("26 (12).txt", "r") as f:
    q = f.readline()
    v = [i.strip().split() for i in f.readlines()]


#просто сразу нахожу ср ар чтобы не занимать память и после чего фильтрую по этому числу
w = 558.1
r = list(filter(lambda x: int(x[1]) > w, v))


#создаю словарь по артикулу после чего собираю в него цену и кол-во проданных и не проданых товаров
a = dict()
for i in r:
    if i[0] in a:
        if i[2] == '1':
            a[i[0]] = [int(i[1]), a[i[0]][1] + 1, a[i[0]][2]]
        else:
            a[i[0]] = [int(i[1]), a[i[0]][1], a[i[0]][2] + 1]
    else:
        if i[2] == '1':
            a[i[0]] = [int(i[1]), 1, 0]
        else:
            a[i[0]] = [int(i[1]), 0, 1]

#по условию артикулы нам не нужны поэтому оставляем только значения и сортируем их по проданному цене и непроданному а потом вручную находим ответы
y = []
for _, h in a.items():
    y.append(h)

o = sorted(y, key=lambda x: (x[2], x[0], -x[1]))
print(o[-1])



#Пики посещаемости

with open("26 (13).txt", "r") as f:
    q = f.readline()
    v = [i.strip().split() for i in f.readlines()]


r = [0] * 1440

for i in v:
    for j in range(int(i[0]), int(i[1]) + 1):
        r[j] += 1

t = max(r)
w = []
for u in r:
    if u == t:
        w.append('1')
    else:
        w.append(' ')

y = ''.join(w).split()
p = list(map(len, y))
print(p)
print(t)



#Задача где организация купила сотрудникам места и нужно найти в ряду два свободных места которые окружают занятые

with open("26 (15).txt", "r") as f:
    q = f.readline()
    v = [i.strip().split() for i in f.readlines()]

# w - max(v[1]) e - max(v[2])
w = 25081
e = 401

matrix = [['0' for _ in range(402)] for _ in range(25082)]

for i in v:
    matrix[int(i[0])][int(i[1])] = '1'

for k in matrix[::-1]:
    c = False
    l = 0
    for j1, j2, j3, j4 in zip(k, k[1:], k[2:], k[3:]):
        l += 1
        if j1 + j2 + j3 + j4 == '1001':
            c = True
            print(matrix.index(k), l)
            break
    if c:
        break


#Игра в клики где часть пропускается

with open("26 (17).txt", "r") as f:
    q = f.readline()
    v = [int(i.strip()) for i in f.readlines()]

v.sort()

line = 0
count = 0
countless = 0
current = 0
maxi = 0
for i in v:

    if i <= line:
        if countless == 5:
            current += 1
            maxi = max(current, maxi)
            continue
        else:
            current = 0
        countless += 1
        count += 1
    else:
        line = i + 1000
        countless = 1
        count += 1


print(count)
print(maxi)