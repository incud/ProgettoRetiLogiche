from pyeda.inter import expr, exprvar, And, Or, Not, truthtable


def get_feature_names(n: int) -> list[str]:
    """Return the names of the features for a boolean function with n inputs."""
    feature_names = []
    for i in range(n):
        feature_names.append(f'#1_CofattorePositivo_x{i}')
        feature_names.append(f'#1_CofattoreNegativo_x{i}')
    return feature_names


def get_feature_vector(tt: truthtable) -> list[float | int]:
    """Return the feature vector for a boolean function given its truth table."""
    features = []
    n = len(tt.inputs)
    for i in range(n):
        cofactor_pos, cofactor_neg = tt.cofactors({tt.inputs[i]})
        features.append([int(y) for y in cofactor_pos.iter_image()].count(1))
        features.append([int(y) for y in cofactor_neg.iter_image()].count(1))
    return features