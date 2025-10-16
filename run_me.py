import click
import src.eda_utils

@click.group()
def cli():
    pass


@cli.command()
@click.argument('n', type=int)
def generate_single_truth_table(n):
    """Generate a single truth table with n inputs."""
    assert n <= 10, "Il numero massimo di variabili di input è 10"
    lst = src.eda_utils.generate_single_truth_table(n)
    lst = [str(x) for x in lst]
    print(' '.join(lst))


@cli.command()
@click.argument('n', type=int)
@click.argument('m', type=int)
def generate_many_truth_tables(n, m):
    """Generate multiple truth tables with n inputs."""
    assert n <= 10, "Il numero massimo di variabili di input è 10"
    for _ in range(m):
        lst = src.eda_utils.generate_single_truth_table(n)
        lst = [str(x) for x in lst]
        print(' '.join(lst))


@cli.command()
@click.argument('datafile', type=click.Path(exists=True))
def create_dnf_expression_from_truthtable(datafile):
    """Create a logical expression from a given truth table (as a string of 0s and 1s)."""
    with open(datafile, 'r') as f:
        for line in f:
            truth_table = line.strip()
            expr = src.eda_utils.create_dnf_expression_from_truthtable(truth_table)
            print(expr)


@cli.command()
@click.argument('datafile', type=click.Path(exists=True))
@click.argument('modelfile_folder', type=click.Path(is_dir=True))
def train_all_models(datafile, modelfile_folder):
    """Train all models."""
    pass


@cli.command()
@click.argument('datafile', type=click.Path(exists=True))
@click.argument('modelfile_folder', type=click.Path(is_dir=True))
def test_all_models(datafile, modelfile_folder):
    """Train all models."""
    pass


@cli.command()
@click.argument('datafile', type=click.Path(exists=True))
@click.argument('modelfile_folder', type=click.Path(is_dir=True))
def optimize_with_ai(datafile, modelfile_folder):
    """Train all models."""
    pass


if __name__ == '__main__':
    cli()
