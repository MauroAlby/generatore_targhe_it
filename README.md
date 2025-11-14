# Generatore di Targhe Italiane

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Status](https://img.shields.io/badge/Status-Working-green)
![Combinazioni](https://img.shields.io/badge/Combinazioni-456.976.000-orange)

## Descrizione

Questo progetto implementa un algoritmo capace di iterare tutte le possibili combinazioni delle targhe automobilistiche italiane introdotte nel formato alfanumerico attuale:

```
AA 000 AA
```

La struttura prevede:

* **due lettere iniziali** (A–Z)
* **tre cifre numeriche** (000–999)
* **due lettere finali** (A–Z)

Il totale delle combinazioni possibili è:

```
26^4 × 10^3 = 456.976.000
```

L’algoritmo simula esattamente la progressione reale delle targhe: incrementi numerici, overflow a 999, avanzamento delle lettere finali e successive, fino al completamento dell’intero spazio combinatorio.

---

## Funzionamento dell'Algoritmo

L’algoritmo utilizza contatori separati per lettere e numeri. Ogni sezione progredisce con logica di overflow controllato:

1. **Incremento dei numeri** (000 → 999)
2. Al raggiungimento di **999**, il blocco numerico si resetta e avanza l’ultima lettera
3. Le lettere avanzano in cascata quando raggiungono l’ultima dell’alfabeto
4. Quando anche la prima lettera supera la Z, il ciclo termina

L’iterazione copre l’intero set di targhe senza duplicazioni e senza salti.

---


## Possibili Sviluppi Futuri

* **Esportazione dei risultati su file di testo** (scrittura progressiva o compressa)
* **Salvataggio su CSV** per analisi successive
* **Generatori filtrati** (es. targhe che iniziano con determinate lettere)
* **Integrazione con API** o visualizzatori grafici

---
## Output di esempio

![Targa Example](images/targa_example.png)

## Licenza

MIT License
