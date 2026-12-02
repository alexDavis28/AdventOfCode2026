pattern = "roygbv"

lookup = {w_1:{w_2:(d%6 if (d := (pattern.find(w_2)-pattern.find(w_1)))!=0 else 6) for w_2 in pattern} for w_1 in pattern}




# program = "r" + "obbvb"
# moves = []
# for i, w in enumerate(program[1:]):
#     move = lookup[program[i]][w]
#     print(move)
#     print(i, program[i], w)
#     moves.append(move)
# print(sum(moves))





# moves = [lookup[program[i]][w] for i,w in enumerate(program[1:])]
# print(sum(moves))
# print([program[i-1] for i in range(len(program))])
# print(program[1:])

# moves = [lookup[("r"+(open("input.txt").read()))[i]][w] for i,w in enumerate(open("input.txt").read())]
# moves = [(i,w) for i,w in enumerate(open("input.txt").read())]
# print(moves)
# print(sum(moves))

# Evil horrible code golf
# print(sum([{w_1:{w_2:(d%6 if (d := ("roygbv".find(w_2)-"roygbv".find(w_1)))!=0 else 6) for w_2 in "roygbv"} for w_1 in "roygbv"}[("r"+(open("input.txt").read()))[i]][w] for i,w in enumerate(open("input.txt").read())]))



program = list("r"+"rybryb")
program = list("r"+(open("input.txt").read()))
dists = []
for i in range(len(program)-1):
    pmoves = sorted([(w_p, lookup[program[i]][w_p], x+i+1) for x, w_p in enumerate(program[i+1:])], key= lambda x: x[1], reverse=True)
    w_m, w_d, w_x = pmoves[0]
    print(pmoves[0])
    dists.append(w_d)
    program.pop(w_x)
    program.insert(i+1, w_m)
print(sum(dists))
print(lookup)
# Wait a second
print(dists)
# Count the rs
rs = program.count("r")
rc = (rs-1)*6
