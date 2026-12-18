from collections import Counter

ids = open("input.txt").read().split()
counts = Counter(int(x) for x in ids)

a, b, c = [id for id, _ in counts.most_common()[-3:]]
print(a * b * c)
