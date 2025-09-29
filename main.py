# https://swapple.fuglede.dk/
import copy
import collections
import sys
import random

ROW = "row"
COL = "col"

start = ((1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1))
target = ((0,1,0,1),(1,0,1,0),(1,0,0,1),(0,1,0,0))
#target = [[1,0,0,0],[1,1,0,0],[1,0,1,0],[1,0,0,1]]
operations = [(ROW, i, j) for i in range(4) for j in range(4) if i!=j] + [(COL, i, j) for i in range(4) for j in range(4) if i!=j]  # 24 operations
#operations = [(ROW, i, j) for i in range(4) for j in range(4) if i!=j]  # 12 operations

def xorr(one, two):
    return (one+two)%2

def operate(operation, matrix):
    #assert operation in operations
    out = [[0,0,0,0] for i in range(4)]

    fro = operation[1]
    to = operation[2]

    for x in range(4):
        for y in range(4):
            if operation[0] == ROW and x == to:
                out[x][y] = xorr(matrix[fro][y], matrix[to][y])
            elif operation[0] == COL and y == to:
                out[x][y] = xorr(matrix[x][fro], matrix[x][to])
            else:
                out[x][y] = matrix[x][y]

    return tuple([tuple(i) for i in out])

seen = set([start])
q = collections.deque([(start, [])])
while q:
    matrix, history = q.popleft()
    for op in operations:
        if random.randint(1,1000) == 1:
            print(history)
        newhist = history[:]
        newhist.append(op)
        res = operate(op, matrix)
        if res == target:
            print("Answer:", newhist)
            sys.exit(0)

        if res not in seen:
            seen.add(res)
            q.append((res, newhist))
