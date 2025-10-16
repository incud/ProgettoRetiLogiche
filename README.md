# Python Project

## Overview

Questo progetto ha l'obiettivo di individuare un modello di machine learning che selezioni le variabili su cui applicare la decomposizione di Shannon, ottimizzando la gestione di funzioni con molte variabili. 

Il modello utilizzato è una random forest, ma viene addestrata una random forest separata per ogni numero di variabili $n$, in modo da adattare la soluzione alle diverse complessità.

## Obiettivo


La **decomposizione di Shannon** è una tecnica fondamentale per semplificare e rappresentare funzioni booleane. Consiste nel suddividere una funzione complessa in sottofunzioni più semplici in base ai valori assunti da una o più variabili, secondo la formula:

$$
f(x_1, \ldots, x_n) = x_i \cdot f_{x_i}(1) + \bar{x_i} \cdot f_{x_i}(0)
$$

Il **problema principale** è scegliere quali variabili utilizzare per la decomposizione. Esistono vari **criteri di scelta**, come la minimizzazione del numero di nodi, il bilanciamento delle sottofunzioni o la riduzione della complessità logica complessiva. Tuttavia, non esiste un criterio universale ottimale: la scelta dipende fortemente dalla struttura della funzione e dal contesto applicativo.

Per questo motivo, è utile **trovare il criterio attraverso il machine learning**. Invece di stabilire regole statiche, si può addestrare un modello che apprenda empiricamente quali scelte di decomposizione portano a rappresentazioni più efficienti, in base a dati osservati su molte funzioni booleane.

Gli **step operativi** sono:
1. **Tradurre la tabella della verità in feature** numeriche o simboliche che rappresentino le proprietà della funzione booleana.  
2. **Valutare l’efficacia dell’ottimizzazione del modello** per ciascun set di feature, misurando quanto migliora la decomposizione o la semplificazione ottenuta.  
3. **Creare un database** con i risultati e **allenare un modello di machine learning** (uno per ogni numero di variabili della funzione booleana) per imparare automaticamente il criterio di scelta più efficace.

## Installazione

Per configurare il progetto, è necessario installare le dipendenze richieste. Puoi farlo eseguendo il seguente comando:

```
pip install -r requirements.txt
```

## Utilizzo

Per stampare l'help, eseguire:

```
python3 run_me.py -h
```

Per generare senza salvare una singola tabella di verità di 4 variabili, eseguire:

```
python3 run_me.py generate_single_truth_table 4
```

Per generare salvando su file una singola tabella di verità di 4 variabili, eseguire:

```
python3 run_me.py generate_single_truth_table 4 >> random_function.txt
```

Per generare salvando su file cento tabelle di verità di 10 variabili, eseguire:

```
python3 run_me.py generate_many_truth_tables 10 100 >> dataset_of_functions.txt
```

Per stampare l'espressione di una tabella di verità salvata in random_function.txt come somma di mintermini, eseguire:

```
python3 run_me.py create_dnf_expression_from_truthtable random_function.txt
```

## Utilizzo desiderato

Questi metodi sono ancora da completare. Deve risultare il seguente funzionamento. 

Il seguente comando avvia il training dei modelli, allenandosi sul dataset di funzioni passatogli e serializzando il file dei modelli nella directory designata. 
```
python3 run_me.py train_all_models dataset_of_functions.txt model_folder
```

Il seguente comando avvia il testing dei modelli, verificando sul dataset di funzioni passatogli e caricando i modelli dalla directory designata. 
```
python3 run_me.py train_all_models dataset_of_functions.txt model_folder
```

Il seguente comando ottimizza una funzione passatogli in input caricando i modelli pre-allenati dalla directory designata. 
```
python3 run_me.py optimize_with_ai random_function.txt model_folder
```
