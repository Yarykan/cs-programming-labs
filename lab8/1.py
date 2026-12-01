def is_valid_command(c):
    return c in ("0", "1", "2", "exit")

def can_burn(p, f):
    return f >= p

def simulate_step(h, s, f, p, g, t):
    f -= p
    s = max(0, s + g - t * p)
    h = max(0, h - s)
    return h, s, f

def get_status(h, s, safe=2):
    if h > 0: return "В полете"
    return "Посадка успешна" if s <= safe else "Авария"

def format_state(h, s, f):
    return f"Высота: {h} | Скорость: {s} | Топливо: {f}"

def main():
    h, s, f, g, t = 20, 2, 8, 2, 2  # Вариант 1
    print(format_state(h, s, f))
    
    while True:
        cmd = input()
        if not is_valid_command(cmd):
            print("Ошибка команды")
            continue
        if cmd == "exit":
            print("Полет прерван")
            break
            
        p = int(cmd)
        if not can_burn(p, f):
            print("Недостаточно топлива")
            continue
            
        h, s, f = simulate_step(h, s, f, p, g, t)
        print(format_state(h, s, f))
        
        status = get_status(h, s)
        if status != "В полете":
            print(status)
            break

main()
