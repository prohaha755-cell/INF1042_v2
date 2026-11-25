import random

n = int(input("combien de fois veux tirer:"))
counts = {1: 0, 2: 0, 3: 0, 4: 0}

for _ in range(n):
  counts[random.randint(1, 4)] += 1

for x in range(1, 5):
  pct = counts[x] / n * 100
  print(f"{x} : {counts[x]} ({pct:.1f}%)")