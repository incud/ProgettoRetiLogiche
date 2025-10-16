import random
from pyeda.inter import expr, exprvar, And, Or, Not


def generate_single_truth_table(n):
    tt = [random.randint(0, 1) for _ in range(2**n)]
    return tt


def create_dnf_expression_from_truthtable(truth_table):
    two_to_n = len(truth_table)
    n = two_to_n.bit_length() - 1
    assert two_to_n == 2**n, "La lunghezza della tabella di verità deve essere una potenza di 2"
    variables = exprvar((f'x{i}' for i in range(n)))
    minterms = []
    for i, val in enumerate(truth_table):
        if val == 1 or val == '1':
            term = []
            for j in range(n):
                if (i >> (n - j - 1)) & 1:
                    term.append(variables[j])
                else:
                    term.append(Not(variables[j]))
            minterms.append(And(*term))
    if minterms:
        return Or(*minterms)
    else:
        return expr(0)