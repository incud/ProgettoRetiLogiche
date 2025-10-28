import click
import src.eda_utils
import src.ml_utils

@click.group()
def cli():
    pass


@cli.command()
@click.argument('n', type=int)
def generate_single_truth_table(n):
    """Generate a single truth table with n inputs."""
    assert n <= 10, "Il numero massimo di variabili di input è 10"
    pyeda_truth_table = src.eda_utils.generate_pyeda_truthtable_randomly(n)
    lst = [str(x) for x in pyeda_truth_table.iter_image()]
    print(''.join(lst))


@cli.command()
@click.argument('n', type=int)
@click.argument('m', type=int)
def generate_many_truth_tables(n, m):
    """Generate multiple truth tables with n inputs."""
    assert n <= 10, "Il numero massimo di variabili di input è 10"
    for _ in range(m):
        pyeda_truth_table = src.eda_utils.generate_pyeda_truthtable_randomly(n)
        lst = [str(x) for x in pyeda_truth_table.iter_image()]
        print(''.join(lst))


@cli.command()
@click.argument('datafile', type=click.Path(exists=True))
def show_features(datafile):
    """Print the feature vector associated with a boolean function given as truth table (as a string of 0s and 1s)."""
    with open(datafile, 'r') as f:
        for line in f:
            output_boolean_fn = line.strip().replace(' ', '')
            tt = src.eda_utils.generate_pyeda_truthtable_from_output_boolean_fn(output_boolean_fn)
            n = len(tt.inputs)
            feature_names = src.ml_utils.get_feature_names(n)
            feature_vector = src.ml_utils.get_feature_vector(tt)
            print("=================================")
            print("Features della tabella di verità:")
            print(tt)
            print("Hanno valore:")
            for name, value in zip(feature_names, feature_vector):
                print(f"\t{name}: {value}")


@cli.command()
@click.argument('datafile', type=click.Path(exists=True))
@click.argument('modelfile_folder', type=click.Path(exists=True))
def train_all_models(datafile, modelfile_folder):
    """Train all models."""
    pass


@cli.command()
@click.argument('datafile', type=click.Path(exists=True))
@click.argument('modelfile_folder', type=click.Path(exists=True))
def test_all_models(datafile, modelfile_folder):
    """Train all models."""
    pass


@cli.command()
@click.argument('datafile', type=click.Path(exists=True))
@click.argument('modelfile_folder', type=click.Path(exists=True))
def optimize_with_ai(datafile, modelfile_folder):
    """Train all models."""
    pass


if __name__ == '__main__':
    cli()
