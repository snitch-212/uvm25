# X
push(0)
mem[100] = pop()
push(8)
mem[101] = pop()
push(15)
mem[102] = pop()
push(12)
mem[103] = pop()
push(1)
mem[104] = pop()
push(6)
mem[105] = pop()
push(11)
mem[106] = pop()

# Y
push(5)
mem[107] = pop()
push(2)
mem[108] = pop()
push(0)
mem[109] = pop()
push(1)
mem[110] = pop()
push(8)
mem[111] = pop()
push(3)
mem[112] = pop()
push(2)
mem[113] = pop()

# Y[0] = X[0] << Y[0]
push(107)
push(mem[pop() + 0])
push(100)
push(mem[pop() + 0])
mem[107] = pop() << pop()

# Y[1] = X[1] << Y[1]
push(107)
push(mem[pop() + 1])
push(100)
push(mem[pop() + 1])
mem[108] = pop() << pop()

# Y[2] = X[2] << Y[2]
push(107)
push(mem[pop() + 2])
push(100)
push(mem[pop() + 2])
mem[109] = pop() << pop()

# Y[3] = X[3] << Y[3]
push(107)
push(mem[pop() + 3])
push(100)
push(mem[pop() + 3])
mem[110] = pop() << pop()

# Y[4] = X[4] << Y[4]
push(107)
push(mem[pop() + 4])
push(100)
push(mem[pop() + 4])
mem[111] = pop() << pop()

# Y[5] = X[5] << Y[5]
push(107)
push(mem[pop() + 5])
push(100)
push(mem[pop() + 5])
mem[112] = pop() << pop()

# Y[6] = X[6] << Y[6]
push(107)
push(mem[pop() + 6])
push(100)
push(mem[pop() + 6])
mem[113] = pop() << pop()
