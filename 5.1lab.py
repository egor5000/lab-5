from itertools import product, combinations
import timeit

arr = list(range(1, 15))  # [1, 2, 3, ..., 14]
n = len(arr)
even_pos = [i for i in range(n) if (i + 1) % 2 == 0 and arr[i] > 0]
def gen_algorithms(a, positions):
    results = []
    k = len(positions)
    for mask in range(1 << k):
        b = a.copy()
        for j in range(k):
            if (mask >> j) & 1:
                b[positions[j]] = 0
        results.append(b)
    return results
def gen_itertools(a, positions):
    results = []
    for choices in product((0, 1), repeat=len(positions)):
        b = a.copy()
        for flag, pos in zip(choices, positions):
            if flag:
                b[pos] = 0
        results.append(b)
    return results
def gen_optimized_with_min_sum(a, positions, p, min_sum):
    results = []
    for combo in combinations(positions, p):
        b = a.copy()
        for pos in combo:
            b[pos] = 0
        if sum(b) >= min_sum:
            results.append(b)
    return results
p = 3              
min_sum = 75     

t_alg = timeit.timeit(lambda: gen_algorithms(arr, even_pos), number=1)
t_py  = timeit.timeit(lambda: gen_itertools(arr, even_pos), number=1)
t_opt = timeit.timeit(lambda: gen_optimized_with_min_sum(arr, even_pos, p, min_sum), number=1)

res_alg = gen_algorithms(arr, even_pos)
res_py  = gen_itertools(arr, even_pos)
res_opt = gen_optimized_with_min_sum(arr, even_pos, p, min_sum)

assert len(res_alg) == len(res_py), "Алгоритмический метод и itertools вернули разное число вариантов!"

total = len(res_alg)
print(f"Часть 1 — все варианты без оптимизации")
print(f"Всего вариантов: {total}\n")

print("Первые 5 вариантов алгоритмическим методом:")
for variant in res_alg[:5]:
    print(variant)
print()

print("Первые 5 вариантов методом itertools:")
for variant in res_py[:5]:
    print(variant)
print()

print(f"Время выполнения алгоритмического метода: {t_alg:.6f} сек")
print(f"Время выполнения питоновского метода:   {t_py:.6f} сек\n")

print(f"Часть 2 — оптимизировано (ровно p={p} обнулений, сумма ≥ {min_sum})")
total_opt = len(res_opt)
print(f"Всего подходящих вариантов: {total_opt}\n")

print("Первые 5 оптимизированных вариантов:")
for variant in res_opt[:5]:
    print(variant)
print()

if res_opt:
    best = max(res_opt, key=sum)
    print(f"Лучший вариант (максимальная сумма {sum(best)}):")
    print(best)
    print()

print(f"Время выполнения оптимизированного метода: {t_opt:.6f} сек")
