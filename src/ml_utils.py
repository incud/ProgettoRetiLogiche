from pyeda.inter import expr, exprvar, And, Or, Not, truthtable


def get_feature_names(n: int) -> list[str]:
    """Return the names of the features for a boolean function with n inputs."""
    feature_names = []
    for i in range(n):
        feature_names.append(f'#1_CofattorePositivo_x{i}')
        feature_names.append(f'#1_CofattoreNegativo_x{i}')
    return feature_names

Feature = float | int
Cost = int

def get_feature_vector(tt: truthtable) -> list[Feature]:
    """Return the feature vector for a boolean function given its truth table."""
    features = []
    n = len(tt.inputs)
    for i in range(n):
        cofactor_pos, cofactor_neg = tt.cofactors({tt.inputs[i]})
        features.append([int(y) for y in cofactor_pos.iter_image()].count(1))
        features.append([int(y) for y in cofactor_neg.iter_image()].count(1))
    return features


def calculate_cost(tt: truthtable) -> list[Cost]:
    """Calculate the cost associated with a boolean function given its truth table."""
    # Il costo di una funzione di <= 4 variabili si calcola immediatamente
    # -> come? ottimizzi con karnaugh (pyEDA) e poi conti i termini della somma di prodotti
    n = len(tt.inputs)
    if n <= 4:
        pass  # TODO: implementare
    # Per funzioni di > 4 variabili, il calcolo viene fatto ricorsivamente
    # con i singoli cofattori
    else:
        costs = []
        for i in range(n):
            cofactor_pos, cofactor_neg = tt.cofactors({tt.inputs[i]})
            cost_pos = calculate_cost(cofactor_pos)
            cost_neg = calculate_cost(cofactor_neg)
            costs.append(cost_pos + cost_neg)
        # Prendi il vettore dei costi
        return costs


def create_dataset(tts: list[truthtable]) -> list[tuple[list[Feature], list[Cost]]]:
    """Create a dataset from a list of truth tables."""
    dataset = []
    for tt in tts:
        feature_vector = get_feature_vector(tt)
        lista_di_costi = calculate_cost(tt)
        dataset.append((feature_vector, lista_di_costi))
    return dataset
