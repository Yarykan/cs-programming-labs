import math


def analyze(levels, threshold):
    min_level = levels[0]
    max_level = levels[0]
    sum_q = 0.0

    loud_count = 0
    first_loud = None
    last_loud = None

    cur_start = 0
    cur_len = 0
    cur_sum_q = 0.0

    best_start = 0
    best_end = 0
    best_len = 0
    best_sum_q = 0.0

    for i, level in enumerate(levels):
        # min / max без min() и max()
        if level < min_level:
            min_level = level
        if level > max_level:
            max_level = level

        q = 10.0 ** (level / 10.0)
        sum_q += q

        if level >= threshold:
            loud_count += 1
            if first_loud is None:
                first_loud = i
            last_loud = i

            if cur_len == 0:
                cur_start = i
            cur_len += 1
            cur_sum_q += q

            if cur_len > best_len:
                best_len = cur_len
                best_start = cur_start
                best_end = i
                best_sum_q = cur_sum_q
        else:
            if cur_len > 0:
                if cur_len > best_len:
                    best_len = cur_len
                    best_start = cur_start
                    best_end = i - 1
                    best_sum_q = cur_sum_q
                cur_len = 0
                cur_sum_q = 0.0

    if cur_len > 0 and cur_len > best_len:
        best_len = cur_len
        best_start = cur_start
        best_end = len(levels) - 1
        best_sum_q = cur_sum_q

    n = len(levels)
    eq_total = 10.0 * math.log10(sum_q / n)

    if loud_count > 0:
        eq_best = 10.0 * math.log10(best_sum_q / best_len)
    else:
        eq_best = None

    return {
        "min_level": min_level,
        "max_level": max_level,
        "eq_total": eq_total,
        "loud_count": loud_count,
        "first_loud": first_loud,
        "last_loud": last_loud,
        "best_start": best_start,
        "best_end": best_end,
        "eq_best": eq_best,
    }


def main():
    threshold = float(input())
    line = input()

    if line.strip() == "":
        print("Нет записи")
        return

    levels = [float(x) for x in line.split()]
    result = analyze(levels, threshold)

    print(
        f"Уровень: от {result['min_level']:.1f} до {result['max_level']:.1f} дБ"
    )
    print(f"Эквивалентный уровень записи: {result['eq_total']:.1f} дБ")
    print(f"Громких секунд: {result['loud_count']}")

    if result["loud_count"] == 0:
        print("Первая громкая секунда: нет")
        print("Последняя громкая секунда: нет")
        print("Самый длинный фрагмент: нет")
        print("Эквивалентный уровень фрагмента: нет")
    else:
        print(f"Первая громкая секунда: {result['first_loud']}")
        print(f"Последняя громкая секунда: {result['last_loud']}")
        print(f"Самый длинный фрагмент: {result['best_start']}-{result['best_end']}")
        print(f"Эквивалентный уровень фрагмента: {result['eq_best']:.1f} дБ")
main()
