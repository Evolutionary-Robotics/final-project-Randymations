# Meta

def u(x): # Unwrap
    return x[0]


# Arithmetic

def ADD(x): # VV
    return f'{u(x[0])} + {u(x[1])}'

def SUB(x): # VV
    return f'{u(x[0])} - {u(x[1])}'

def MUL(x): # VV
    return f'{u(x[0])} * {u(x[1])}'

def DIV(x): # VV
    return f'{u(x[0])} / {u(x[1])}'

def MOD(x): # VV
    return f'{u(x[0])} % {u(x[1])}'

def AND(x): # VV
    return f'{u(x[0])} & {u(x[1])}'

def OR(x): # VV
    return f'{u(x[0])} | {u(x[1])}'

def XOR(x): # VV
    return f'{u(x[0])} ^ {u(x[1])}'

def NOT(x): # V
    return f'~{u(x[0])}'

def SHL(x): # VV
    return f'{u(x[0])} << {u(x[1])}'

def SHR(x): # VV
    return f'{u(x[0])} >> {u(x[1])}'

arithmetic = [ADD, SUB, MUL, DIV, MOD, AND, OR, XOR, NOT, SHL, SHR]


# Logical

def GT(x): # VV
    return f'{u(x[0])} > {u(x[1])}'

def LT(x): # VV
    return f'{u(x[0])} < {u(x[1])}'

def GTE(x): # VV
    return f'{u(x[0])} >= {u(x[1])}'

def LTE(x): # VV
    return f'{u(x[0])} <= {u(x[1])}'

logical = [GT, LT, GTE, LTE]


# Statements

def IF(x): # LVA
    return f'''\
if {x[0]()}:
    {x[1][0]} = {x[2]()}
else:
    {x[1][0]} = {u(x[3])}\
'''

def ASN(x): # VA
    return f'{x[1][0]} = {x[2]()}'

statements = [IF, ASN]
