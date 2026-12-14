M = open("in.txt", "r").read().split("\n")

n1 = 0
n2 = 0
W = len(M[0])
H = len(M)
for r, row in enumerate(M):
    for c, char in enumerate(row):
        if char == "#":
            for nc, nchar in enumerate(row[c + 1 :]):
                if nchar == "#":
                    d = nc + 1
                    if r + d < len(M):
                        if M[r + d][c] == "#" and M[r + d][c + d] == "#":
                            n1 += 1
                            n2 += 1
            for nc in range(c+1, W):
                for nr in range(r+1,H):
                    if M[nr][nc] == "#":
                        dw, dh = nc - c, nr - r
                        if r+ dw < H and 0 <= c-dh < W and r+dw+dh < H and 0 <= c -dh + dw < W:
                            if M[r + dw][c - dh ] == "#" and M[r + dw + dh][c - dh + dw] == "#":
                                n2 += 1
print(n1)
print(n2)
