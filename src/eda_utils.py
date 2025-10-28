import random
from pyeda.inter import expr, exprvar, And, Or, Not, truthtable


def get_number_of_variables_from_output_boolean_fn(output_boolean_fn: str) -> int:
    """
    Get the number of variables from the length of the output truth table.

    :param: output_boolean_fn: A string of '0's and '1's representing the output truth table.
    :return: The number of variables n.
    """
    two_to_n = len(output_boolean_fn)
    n = two_to_n.bit_length() - 1
    assert two_to_n == 2**n, "La lunghezza della tabella di verità deve essere una potenza di 2"
    return n


def generate_pyeda_truthtable_from_output_boolean_fn(output_boolean_fn: str) -> truthtable:
    """
    Generate a pyEDA truthtable from a string representing the output truth table.

    :param: output_boolean_fn: A string of '0's and '1's representing the output truth table.
    :return: A pyEDA truthtable object.
    """
    n = get_number_of_variables_from_output_boolean_fn(output_boolean_fn)
    X = [exprvar(f'x{i}') for i in range(n)]
    tt = truthtable(X, [int(bit) for bit in output_boolean_fn])
    return tt


def generate_pyeda_truthtable_randomly(n: int) -> truthtable:
    """
    Generate a random pyEDA truthtable with n variables.

    :param: n: Number of variables.
    :return: A pyEDA truthtable object.
    """
    output_boolean_fn = [random.randint(0, 1) for _ in range(2**n)]
    tt = generate_pyeda_truthtable_from_output_boolean_fn(output_boolean_fn)
    return tt
