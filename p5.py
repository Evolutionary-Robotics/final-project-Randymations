import random
import matplotlib.pyplot as plt
import functions as f
import pfunctions as pf

def main():
    # DO NOT USE ARRAY MULTIPLICATION FOR WRAPPED VALUES -- ALL REFS WILL BE THE SAME
    pvars = [[0] for _ in range(plen + nin)]                            # The namespace for the program represented by an array of length-one lists of integers such that the program can be generated with pointers to the future values
    program = [lambda: 0] * plen                                        # List of functions to be executed with no parameters representing the program to optimize
    weights = [random.randint(0, w) for w in maxWeights]                # Program weights
    iobl = (nin + nout)                                                 # IO block length
    io = [[random.randint(0, dirmax)] for _ in range(trials * iobl)]    # Block of random ins and outs to optimize a function for
    outs = [0] * (trials * nout)                                        # Actual program outputs
    bestOuts = [[0] for _ in range(trials * nout)]                      # Actual program outputs of best program
    fitnessah = [0] * generations                                       # Average fitness history across all generations
    bestFitnessah = [0] * generations                                   # Best fitness so far across all generations

    fail = False                                                        # Flag for if program errored (tried to divide by zero)
    bestWeights = [0] * len(weights)                                    # Init previous weights for later
    bestFitness = 0                                                     # Init best fitness for later
    for i in range(g := generations):
        setProgram(f, weights, pvars, program)
        print(f'{i+1}/{g} ' + '█'*(n := int((i * 100) / g)) + '░'*(99-n) + ' '*(len(str(g-i))-1) + '\r', end='')
        for j in range(trials):
            ioblos = j * iobl # IO block length offset
            pvars[0:nin] = io[ioblos:ioblos+nin] # Set the allocated slots in the program namespace to the generated trial inputs
            try:
                for line in program:
                    line()
            except (ZeroDivisionError, ValueError, OverflowError, MemoryError):
                fail = True
                break
            for k in range(nout):
                outs[j*nout+k] = pvars[-nout+k][0]
            for k in range(nout):
                fitnessah[i] -= abs(io[ioblos+nin+k][0] - outs[j*nout+k])
        fitness = fitnessah[i]
        if i > 0 and (fitnessah[i-1] > fitness or fail): # If prev gen is more fit or program error then revert
            weights = bestWeights
            bestFitnessah[i] = bestFitness
        else:
            bestWeights = weights
            bestOuts = outs.copy()
            bestFitness = fitness
            bestFitnessah[i] = fitness
        fail = False
        r = random.randint(0, len(weights)-1)
        weights[r] = random.randint(0, maxWeights[r])

    print(getText(bestWeights, io, bestOuts, bestFitnessah[-1]))
    plt.plot(bestFitnessah)
    plt.xlabel("Generations")
    plt.ylabel("Fitness")
    plt.show()


def setProgram(f, weights, pvars, program):

    def getVar(w):
        if w <= dirmax:
            return [w]
        return pvars[w - dirmax - 1]
    
    structure = getStructure(f, getVar)
    for i in range(plen):
        blocks = [structure[n](weights[i * wlen + n]) for n in range(len(structure))]
        program[i] = (lambda blocks, i: lambda: blocks[0]((lambda: blocks[1]((blocks[3], blocks[4])), pvars[nin+i], lambda: blocks[2]((blocks[5], blocks[6])), pvars[nin-1+i])))(blocks, i)

def getStructure(f, getVar):
    getWrapper = lambda l: lambda i: l[i]
    return (getWrapper(f.statements), getWrapper(f.logical), getWrapper(f.arithmetic), getVar, getVar, getVar, getVar)

def getMaxWeights():
    Vlb = dirmax + nin
    Al = len(f.arithmetic)-1
    Ll = len(f.logical)-1
    Sl = len(f.statements)-1
    weights = [0] * (plen * wlen)
    for i in range(plen):
        Vl = Vlb + i
        weights[i*wlen:(i+1)*wlen] = (Sl, Ll, Al, Vl, Vl, Vl, Vl)
    return weights

def getText(weights, io, outs, fitness):
    t = '\n'
    pvars = [['in_1'], ['in_2']] + [[chr(65+i)] for i in range(plen)]
    program = [lambda: ''] * plen
    setProgram(pf, weights, pvars, program)
    for line in program:
        t += line() + '\n'
    t += f'return {pvars[len(pvars)-1][0]}\n'
    t += f'\nFitness = {fitness}\n'
    for i in range(trials):
        os = i * (nin + nout) # Offset
        for j in range(nin):
            t += f'in_{j+1} = {io[os+j][0]}; '
        for j in range(nout):
            t += f'expected_out_{j+1} = {io[os+nin+j][0]}; '
        for j in range(nout):
            t += f'actual_out_{j+1} = {outs[i*nout+j]}; '
        t += '\n'
    return t


#random.seed(0)                             # Set random seed for testing
wlen = len(getStructure(f, lambda _: None)) # Length of weights for a single line
nin = 2                                     # Number of program inputs
nout = 1                                    # Number of program outputs
plen = 10                                   # Program length
dirmax = 10                                 # Maximum number allowed to appear in a program as a constant - Also bound on trials values
trials = 3                                  # Number of input/output sets used to test a program
generations = 1000                          # Evolution generations
maxWeights = getMaxWeights()                # Get and remember max possible weights for later evolution

main()
