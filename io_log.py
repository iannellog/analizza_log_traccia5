"""
Modulo di utilità per la lettura e scrittura di file JSON
relativi ai log e ai risultati dell'analisi.
"""

import json
from typing import Any


def leggi_log_da_file(percorso_file: str) -> list[list[Any]]:
    """
    Legge un file JSON contenente la lista dei log.

    Parameters
    ----------
    percorso_file : str
        Percorso del file JSON di input.

    Returns
    -------
    list[list[Any]]
        Lista di log, dove ogni log è una lista di 8 elementi.

    Raises
    ------
    FileNotFoundError
        Se il file indicato non esiste.
    json.JSONDecodeError
        Se il contenuto del file non è un JSON valido.
    ValueError
        Se la struttura dei dati caricati non è quella attesa.
    """
    with open(percorso_file, "r", encoding="utf-8") as f:
        dati = json.load(f)

    # Controllo minimo sulla struttura: ci aspettiamo una lista di liste
    if not isinstance(dati, list):
        raise ValueError("Il file JSON non contiene una lista di log.")

    for riga in dati:
        if not isinstance(riga, list) or len(riga) < 5:
            raise ValueError("Ogni log deve essere una lista con almeno 5 elementi.")

    return dati


def scrivi_risultati_json(dati: dict, percorso_file: str) -> None:
    """
    Salva i risultati dell'analisi in formato JSON.

    Parameters
    ----------
    dati : dict
        Dizionario contenente i risultati dell'analisi.
    percorso_file : str
        Percorso del file JSON di output.

    Returns
    -------
    None
    """
    with open(percorso_file, "w", encoding="utf-8") as f:
        json.dump(dati, f, indent=4, ensure_ascii=False)
