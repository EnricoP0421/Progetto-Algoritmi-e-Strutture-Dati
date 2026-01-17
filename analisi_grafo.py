import csv


def leggi_grafo(nome_file):
    matrice = []
    with open(nome_file, 'r') as file:
        lettore = csv.reader(file)
        for riga in lettore:
            riga_numeri = [float(x) if x else 0 for x in riga]
            matrice.append(riga_numeri)
    return matrice


def e_orientato(matrice):
    n = len(matrice)
    for i in range(n):
        for j in range(i + 1, n):
            if matrice[i][j] != matrice[j][i]:
                return True
    return False


def dijkstra(matrice, sorgente):
    n = len(matrice)
    distanze = [float('inf')] * n
    predecessori = [None] * n
    visitati = [False] * n
    
    distanze[sorgente] = 0
    
    for _ in range(n):
        min_dist = float('inf')
        nodo_min = -1
        for i in range(n):
            if not visitati[i] and distanze[i] < min_dist:
                min_dist = distanze[i]
                nodo_min = i
        
        if nodo_min == -1:
            break
        
        visitati[nodo_min] = True

        for vicino in range(n):
            peso = matrice[nodo_min][vicino]
            if peso > 0 and not visitati[vicino]:
                nuova_distanza = distanze[nodo_min] + peso
                if nuova_distanza < distanze[vicino]:
                    distanze[vicino] = nuova_distanza
                    predecessori[vicino] = nodo_min
    
    return distanze, predecessori


def ricostruisci_cammino(predecessori, destinazione):
    if predecessori[destinazione] is None:
        return [destinazione]
    
    cammino = []
    nodo = destinazione
    while nodo is not None:
        cammino.append(nodo)
        nodo = predecessori[nodo]
    
    return list(reversed(cammino))


def stampa_risultati(matrice, sorgente, distanze, predecessori):
    """Stampa i risultati"""
    print("\n" + "="*60)
    print("RISULTATI ANALISI GRAFO")
    print("="*60)

    if e_orientato(matrice):
        print("\n1) Il grafo è ORIENTATO")
    else:
        print("\n1) Il grafo è NON ORIENTATO")

    print("\n2) Algoritmo applicato: DIJKSTRA")
    print(f"   Nodo sorgente: {sorgente}")

    print("\n3) Cammini minimi:")
    print("-"*60)
    print(f"{'Nodo':<8} {'Distanza':<12} {'Cammino'}")
    print("-"*60)
    
    for nodo in range(len(matrice)):
        if distanze[nodo] == float('inf'):
            print(f"{nodo:<8} {'∞':<12} Non raggiungibile")
        else:
            cammino = ricostruisci_cammino(predecessori, nodo)
            cammino_str = " → ".join(map(str, cammino))
            print(f"{nodo:<8} {distanze[nodo]:<12.1f} {cammino_str}")
    
    print("="*60)


if __name__ == "__main__":
    nome_file = input("Nome del file CSV: ")
    sorgente = int(input("Nodo sorgente (default 0): ") or "0")

    print(f"\nCaricamento grafo da '{nome_file}'...")
    matrice = leggi_grafo(nome_file)
    print(f"Grafo caricato: {len(matrice)} nodi")

    distanze, predecessori = dijkstra(matrice, sorgente)

    stampa_risultati(matrice, sorgente, distanze, predecessori)
