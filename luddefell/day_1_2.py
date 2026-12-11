from collections import Counter

raw_data = """
123
1323
123
12490
"""

ids = raw_data.split()
def top3_prod(ids):
    counter = Counter(ids)
    most_coms = counter.most_common(3)
    print(most_coms)
    return int(most_coms[0][0]) * int(most_coms[1][0]) * int(most_coms[2][0])
print(top3_prod(ids))