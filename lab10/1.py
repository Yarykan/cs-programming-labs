def selection_sort(hooks):
    n = len(hooks)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if hooks[j][1] < hooks[min_idx][1]:
                min_idx = j
        hooks[i], hooks[min_idx] = hooks[min_idx], hooks[i]
    return hooks


def can_place(hooks, k, d):
    # жадно выбираем крючки с промежутком >= d
    chosen = [hooks[0]]
    last = hooks[0][1]
    for label, coord in hooks[1:]:
        if coord - last >= d:
            chosen.append((label, coord))
            last = coord
            if len(chosen) == k:
                return chosen
    return None


def find_best(hooks, k):
    low = 0
    high = hooks[-1][1] - hooks[0][1] + 1  
    best = None
    while high - low > 1:
        mid = (low + high) // 2
        plan = can_place(hooks, k, mid)
        if plan is not None:
            low = mid
            best = plan
        else:
            high = mid
    return low, can_place(hooks, k, low)


def main():
    n, k = map(int, input().split())
    hooks = []
    for _ in range(n):
        label, coord = input().split()
        hooks.append((label, int(coord)))
    hooks = selection_sort(hooks)
    d, plan = find_best(hooks, k)
    print(f"Расстояние: {d} см")
    for label, coord in plan:
        print(label, coord)


main()
