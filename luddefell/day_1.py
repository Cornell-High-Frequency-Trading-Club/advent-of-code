raw data = 
"""
123
1323
123
12490
"""

ids = raw_data.split()
def top3_prod(ids):
    hist = dict()
    for id in ids:
        if id not in hist:
            hist[id] = 1
        hist[id] += 1
    listcov = hist.items()
    # key bs is from stack overflow
    top3 = sorted(listcov,reverse=True, key=lambda item: item[1])[:3]
    print(top3)
    product = int(top3[0][0]) * int(top3[1][0]) * int(top3[2][0])
    return product
print(top3_prod(ids))
