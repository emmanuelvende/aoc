W = "roygbv"


def dist_to_next_wp(fromwp, nextwp):
    i = W.index(fromwp) + 1
    if nextwp in W[i:]:
        return W[i:].index(nextwp) + 1
    else:
        return (W[i:] + W).index(nextwp) + 1


route = open("in.txt", "r").read()


def print_dist(theroute):
    fromwp, dist = "r", 0
    for nextwp in theroute:
        d = dist_to_next_wp(fromwp, nextwp)
        dist += d
        fromwp = nextwp
    print(dist)

print_dist(route)

rroute = ""
for x in "rvbgyo":
    rroute += route.count(x) * x

print_dist(rroute)
