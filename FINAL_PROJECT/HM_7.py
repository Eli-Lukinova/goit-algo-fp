import random
import matplotlib.pyplot as plt

N = 1000000
sum_counts = {i: 0 for i in range(2, 13)}

for _ in range(N):
    s = random.randint(1, 6) + random.randint(1, 6)
    sum_counts[s] += 1

prob_table = {
    2: 1/36, 3: 2/36, 4: 3/36, 5: 4/36, 6: 5/36,
    7: 6/36,
    8: 5/36, 9: 4/36, 10: 3/36, 11: 2/36, 12: 1/36
}

print("Сума | Монте-Карло | Аналітична")
print("-" * 50)

for s in range(2, 13):
    mc_prob = sum_counts[s] / N * 100
    analytic_prob = prob_table[s] * 100
    print(f"{s:4d} | {mc_prob:10.2f}% | {analytic_prob:10.2f}%")

plt.bar(
    range(2, 13),
    [sum_counts[s] / N * 100 for s in range(2, 13)]
)

plt.title(f"Ймовірності сум двох кубиків (N={N})")
plt.xlabel("Сума")
plt.ylabel("Ймовірність (%)")
plt.grid(True, alpha=0.3)
plt.show()