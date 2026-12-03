lines = open("in.txt", "r").read().split("\n")
ids = [int(x) for x in lines]
ids_set = set(ids)
nbs = [(id, ids.count(id)) for id in ids_set]
nbs_sorted = sorted(nbs, key=lambda x: x[1], reverse=True)

r1 = nbs_sorted[0][0] * nbs_sorted[1][0] * nbs_sorted[2][0]
print(r1)

r2 = nbs_sorted[-1][0] * nbs_sorted[-2][0] * nbs_sorted[-3][0]
print(r2)
