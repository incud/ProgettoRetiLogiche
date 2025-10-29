# Applicazioni AI di ottimizzazione di reti logiche

La **sintesi di funzioni booleane** in circuiti quanto più compatti possibile è un passaggio fondamentale per la realizzazione di calcolatori efficienti, sia in termini di spazio che di tempo di calcolo.  

In classe abbiamo visto come ottimizzare **funzioni booleane fino a quattro variabili** utilizzando le **mappe di Karnaugh**. Tuttavia, quando il numero di variabili cresce, questo approccio diventa rapidamente impraticabile, e si rende necessario l’uso di **tecniche più generali e sistematiche**. Una di queste è la **decomposizione di Shannon**.  

La decomposizione di Shannon si basa sulla seguente identità, valida per ogni funzione booleana $ f(x_1, \ldots, x_n) $:

$
f(x_1, \ldots, x_n) = x_i \cdot f_{x_i=1}(x_1, \ldots, x_{i-1}, x_{i+1}, \ldots, x_n)
\;+\;
\overline{x_i} \cdot f_{x_i=0}(x_1, \ldots, x_{i-1}, x_{i+1}, \ldots, x_n)
$

Questa formula permette di **scomporre ricorsivamente** una funzione complessa in due funzioni più semplici, ciascuna ottenuta fissando il valore di una variabile. In tal modo si può costruire un circuito combinatorio mediante un **albero decisionale**, dove ogni livello corrisponde alla decomposizione rispetto a una variabile.  

La qualità del circuito risultante **dipende fortemente dall’ordine** con cui vengono scelte le variabili per la decomposizione.  
Scelte diverse generano circuiti di dimensioni e profondità differenti. Trovare la **sequenza ottimale di variabili** per decomporre una funzione è un **problema computazionalmente difficile**, poiché lo spazio delle possibili permutazioni cresce esponenzialmente con il numero di variabili.  

Per scegliere una buona sequenza di decomposizione si ricorre a **criteri euristici**, noti in letteratura, che stimano quale variabile porti al miglior compromesso tra semplicità e bilanciamento dei sotto-circuiti.  
Un approccio più sofisticato consiste nel **lasciare che un modello di machine learning** apprenda dai dati un **nuovo criterio di scelta**, eventualmente migliorando quelli esistenti.  

L’obiettivo del progetto è **passare da un dataset di tabelle di verità** a un sistema in grado di:  
1. **estrarre feature note** associate alla funzione booleana;  
2. **allenare un modello di machine learning** che, date queste feature, **predica quale variabile decomporre** in modo da ottenere una sintesi del circuito più compatta possibile.

## Descrizione del progetto

### Esempio

Si consideri la seguente funzione booleana $f(A,B,C)$: 

| A | B | C | f(A,B,C) |
|:-:|:-:|:-:|:---------:|
| 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 1 |
| 1 | 1 | 1 | 1 |

Applicando la decomposizione di Shannon rispetto ad $ A $:

$$
f = A \cdot f_{A=1} + \overline{A} \cdot f_{A=0}
$$

Si ottiene:
$$
f_{A=1}(B,C) = 1, \quad f_{A=0}(B,C) = B \cdot C
$$
quindi
$$
f(A,B,C) = A + \overline{A} \cdot (B \cdot C)
$$
Il primo cofattore è costante e la decomposizione risulta compatta.

Se invece si decompone rispetto a $ B $:
$$
f = B \cdot f_{B=1} + \overline{B} \cdot f_{B=0}
$$
con
$$
f_{B=1}(A,C) = A + C, \quad f_{B=0}(A,C) = A
$$
e quindi
$$
f(A,B,C) = B \cdot (A + C) + \overline{B} \cdot A
$$
entrambi i cofattori sono non costanti e la struttura si complica.

Analogamente, decomponendo rispetto a $ C $:
$$
f_{C=1}(A,B) = A + B, \quad f_{C=0}(A,B) = A
$$
$$
f(A,B,C) = C \cdot (A + B) + \overline{C} \cdot A
$$
anche qui i cofattori non sono costanti.  

Si conclude che scegliere $ A $ come variabile di decomposizione è ottimale, poiché produce un cofattore costante $ f_{A=1}=1 $ e una rappresentazione più compatta.

### Dalla tabella di verità alle features

Come possiamo capire dalla tabella di verità quale feature scegliere secondo il criterio "se la variabile decompone la funzione in cofattori costanti, allora questa deve essere scelta"?  
L’idea è che, se fissando una variabile a 0 o a 1 la funzione assume un valore costante, allora quella variabile ha un forte potere di semplificazione nella decomposizione di Shannon.

A partire dalla tabella di verità, possiamo estrarre dei dati numerici (feature) che ci aiutano nella scelta. Per esempio, per ogni variabile $X$, definiamo:

- $\#1CP\_X$: numero di valori a 1 del cofattore positivo $f_{X=1}$
- $\#1CN\_X$: numero di valori a 1 del cofattore negativo $f_{X=0}$

Per la funzione $f(A,B,C) = A + (B \cdot C)$ si ottiene:

| Variabile | #1CP_X | #1CN_X | Osservazione |
|:----------:|:------:|:------:|:-------------|
| A | 4 | 1 | il cofattore positivo è costante 1 |
| B | 3 | 2 | nessun cofattore costante |
| C | 3 | 2 | nessun cofattore costante |

Da queste feature possiamo costruire un vettore numerico:  
$
\text{Feature}(f) = \left[\begin{array}{c}
\#1CP\_A \\ 
\#1CN\_A \\
\#1CP\_B \\ 
\#1CN\_B \\ 
\#1CP\_C \\
\#1CN\_C
\end{array}\right] = 
\left[
    \begin{array}{c} 4 \\ 1 \\ 3 \\ 2 \\ 3 \\ 2 \end{array}
\right]
$

In base al criterio scelto, la variabile ottimale da decomporre è quella per cui almeno uno dei due cofattori è costante, cioè $A$, poiché $f_{A=1}$ è costante 1. Dal vettore di feature questo si vede nella feature $\#1CP\_A$ avente valore $2^n/2=8/2=4$. 

**Obiettivo**: trovare *altre*, nuove feature che possano essere utili. Cerca su internet/chatgpt. 

### Modello di machine learning


### Testare il modello


## Installazione

Per configurare il progetto, è necessario installare le dipendenze richieste. Puoi farlo eseguendo il seguente comando:

```
python3 -m pip install -r requirements.txt
```

**Pip** è il **gestore di pacchetti ufficiale di Python**. Serve per installare, aggiornare e gestire librerie e moduli Python provenienti dal **Python Package Index (PyPI)**, la piattaforma ufficiale che ospita migliaia di pacchetti open-source. In pratica, con `pip` puoi aggiungere facilmente nuove funzionalità a Python. 

Se hai già Python 3.4 o superiore `pip` è **già incluso** automaticamente. Puoi verificarlo con:
```bash
python3 -m pip --version
```
Se non è installato, scarica lo script ufficiale `get-pip.py` da [https://bootstrap.pypa.io/get-pip.py](https://bootstrap.pypa.io/get-pip.py)


## Utilizzo

Per stampare l'help, eseguire:
```bash
python3 run_me.py --help
```

### Generazione di tabelle di verità e utilizzo di pyEDA

Per generare senza salvare una singola tabella di verità di 4 variabili, eseguire:
```bash
python3 run_me.py generate-single-truth-table 4
```
Questo comando genera una stringa $2^n$ (nel comando sopra, $2^4=16$) bit separati da uno spazio. Essi devono essere interpretati come gli output della funzione booleana per gli input ordinati in modo crescente ($00..00$ poi $00..01$ ecc). 

Per generare salvando su file una singola tabella di verità di 4 variabili, eseguire:

```bash
python3 run_me.py generate-single-truth-table 4 >> random_function.txt
```

Per generare salvando su file cento tabelle di verità di 10 variabili, eseguire:

```bash
python3 run_me.py generate-many-truth-tables 10 100 >> dataset_of_functions.txt
```

### Generazione di vettori di feature da tabelle di verità

Nel file `src.ml_utils` sono presenti due funzioni `get_feature_names` e `get_feature_vector`.
* `get_feature_names` ritorna una lista di stringhe con i nomi delle feature, dato il numero di variabili della funzione (nota, per \# di variabili diverso avremo un \# diverso di feature)
    - Esempio: `get_feature_names(3)` nel mio caso è 
    ['\#1CP\_A', '\#1CN\_A', '\#1CP\_B', '\#1CN\_B', '\#1CP\_C', '\#1CN\_C']
    - Esempio: `get_feature_names(4)` nel mio caso è 
    ['\#1CP\_A', '\#1CN\_A', '\#1CP\_B', '\#1CN\_B', '\#1CP\_C', '\#1CN\_C', '\#1CP\_D', '\#1CN\_D']
* `get_feature_vector` riceve in input una tabella di verità e ritorna in output il vettore di feature (ha elementi interi o float). 
    * Esempio: `get_feature_vector(tabella_dell_esempio)` nel mio caso è [4, 1, 3, 2, 3, 2]

Come aiuto, per stampare le feature di una tabella di verità ho creato il comando
```bash
python3 run_me.py show-features random_function.txt
```
che stampa le feature generate da una o più tabelle. Questo comando usa al suo interno `get_feature_names` e `get_feature_vector`.


### Funzione da imparare

La funzione che il modello di machine learning deve imparare come scegliere la variabile con cui decomporre la tabella di verità partendo dal vettore di feature (non dalla tabella di verità stessa perchè troppo grande), 
$$f(\text{features}) = x, \qquad x \text{ miglior variabile per decomporre la funzione}.$$

Per questo dobbiamo creare diversi dataset, uno per ogni "numero di variabili" da 5 a 10 (una funzione di 4 o meno variabili si semplifica in modo esatto ed efficiente con Karnaugh), del tipo $\{(x, y)\}$ dove $x$ è il vettore di feature della tabella di verità e $y$ è il nome o indice della variabile che porta alla miglior decomposizione di Shannon. 

Una volta ottenuti i dataset $D_5, D_6, ..., D_{10}$ occorre allenare altrettanti modelli (consiglio random forest). 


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
