M = open("in.txt", "r").read().split("\n")

n = 0
for r, row in enumerate(M):
    for c, char in enumerate(row):
        if char == "#":
            for nc, nchar in enumerate(row[c + 1 :]):
                if nchar == "#":
                    d = nc + 1
                    if r + d < len(M):
                        if M[r + d][c] == "#" and M[r + d][c + d] == "#":
                            n += 1
print(n)
