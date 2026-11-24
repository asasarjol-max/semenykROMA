# товар: [назва, ціна, залишок, у кошику]
P = [["Ноутбук", 33000, 5, 0], ["Чайник", 2500, 10, 0], ["Планшет", 12999, 7, 0],
     ["Холодильник", 50000, 4, 0], ["Телефон", 68000, 3, 0]]
cart = lambda: [p for p in P if p[3]]


def show(items, k):  # k=2 показує залишок, k=3 кількість у кошику
    for i, p in enumerate(items, 1):
        print(i, p[0], p[1], "грн,", p[k], "шт.")
    if not items:
        print("порожньо")
    elif k == 3:
        print("разом:", sum(p[1] * p[3] for p in items), "грн")


def pick(items, k):  # питає номер і кількість
    show(items, k)
    if items:
        n, q = input("номер: "), input("кількість: ")
        if n.isdigit() and q.isdigit() and 0 < int(n) <= len(items):
            return items[int(n) - 1], int(q)
        print("неправильний ввід")


def add():
    r = pick(P, 2)
    if r:
        p, q = r
        if 0 < q <= p[2] - p[3]:
            p[3] += q
        else:
            print("неправильна кількість")


def remove():
    r = pick(cart(), 3)
    if r:
        r[0][3] = max(0, r[0][3] - r[1])


def buy():
    show(cart(), 3)
    if cart() and input("купити? (так/ні): ") == "так":
        for p in cart():
            p[2] -= p[3]
            p[3] = 0
        print("покупку здійснено")


def admin():
    login, password = input("логін: "), input("пароль: ")
    if login == "boss" and password == "729154":
        for p in sorted(P, key=lambda p: p[2]):
            print(p[0], "-", p[2], "шт.")
    else:
        print("неправильний логін або пароль")


while True:
    c = input("\n1 каталог\n2 додати в кошик\n3 кошик\n4 видалити з кошика\n5 купити\n6 адмін\n0 вийти\nваш вибір: ")
    if c == "0":
        break
    {"1": lambda: show(P, 2), "2": add, "3": lambda: show(cart(), 3), "4": remove,
     "5": buy, "6": admin}.get(c, lambda: print("невірний вибір"))()
