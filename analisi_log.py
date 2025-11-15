"""
Modulo che contiene le funzioni per l'analisi dei log.

In particolare, a partire da una Tabella2D_RO che contiene i log,
calcola per ogni data:
    - il numero di utenti diversi che hanno eseguito un accesso;
    - il numero di eventi diversi associati a quella data.
"""

from collections import defaultdict
from typing import Any, Dict

from utilities.griglia_di_liste_RO import Tabella2D_RO


def crea_tabella_da_lista(lista_log: list[list[Any]]) -> Tabella2D_RO:
    """
    Crea un oggetto Tabella2D_RO a partire da una lista di log.

    Parameters
    ----------
    lista_log : list[list[Any]]
        Lista di log, ognuno rappresentato come lista.

    Returns
    -------
    Tabella2D_RO
        Tabella bidimensionale read-only con i log.
    """
    return Tabella2D_RO(lista_log)


def analizza_log_da_tabella(tabella: Tabella2D_RO) -> Dict[str, Dict[str, int]]:
    """
    Analizza i log contenuti nella Tabella2D_RO.

    Per ogni data (ignorando l'ora) calcola:
        - il numero di utenti diversi che hanno eseguito un accesso;
        - il numero di eventi diversi associati a quella data.

    La data viene ricavata dal primo elemento di ciascuna riga (indice 0),
    che contiene una stringa nel formato "gg/mm/aaaa hh:mm" oppure simile.

    Parameters
    ----------
    tabella : Tabella2D_RO
        Tabella che contiene i log, una riga per log.

    Returns
    -------
    dict
        Dizionario con la seguente struttura:

        {
            "gg/mm/aaaa": {
                "utenti_diversi": <int>,
                "eventi_diversi": <int>
            },
            ...
        }
    """
    n_righe, _ = tabella.size()

    # Struttura intermedia:
    # data -> {"utenti": set(...), "eventi": set(...)}
    aggregati = defaultdict(lambda: {"utenti": set(), "eventi": set()})

    for i in range(n_righe):
        try:
            riga = tabella.get_riga(i)

            data_ora = riga[0]   # es. "3/11/2021 18:42"
            utente = riga[1]     # identificativo utente
            evento = riga[4]     # descrizione breve dell'evento

            if not isinstance(data_ora, str):
                # Se la data/ora non è una stringa, la riga viene ignorata
                continue

            # Ci interessa solo la parte di data (prima dello spazio)
            data_sola = data_ora.split(" ")[0]

            aggregati[data_sola]["utenti"].add(utente)
            aggregati[data_sola]["eventi"].add(evento)

        except Exception:
            # In caso di riga malformata si prosegue senza interrompere l'analisi
            continue

    # Costruzione del dizionario finale:
    # convertiamo i set in numeri interi
    risultati: Dict[str, Dict[str, int]] = {}

    for data in sorted(aggregati.keys()):
        info = aggregati[data]
        risultati[data] = {
            "utenti_diversi": len(info["utenti"]),
            "eventi_diversi": len(info["eventi"]),
        }

    return risultati
