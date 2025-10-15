import numpy as np
import math
from parameters import NUMBER_OF_SAMPLES, NUMBER_OF_BINS_HISTOGRAM, PLIK_ROZKLAD_NORMALNY,PLIK_ROZKLAD_GAUSSA, RADIUS





def gen_uniform_distribution(number_of_samples):
    """Generuje próbki z rozkładu jednostajnego na przedziale [0, 1)."""
    return np.random.uniform(0, 1, number_of_samples)

def gen_normal_distribution(number_of_samples):
    """Generuje próbki z rozkładu normalnego (średnia=0, odchylenie standardowe=1)."""
    return np.random.normal(0, 1, number_of_samples)

def generate_truncated_normal(size):
    """Generuje próbki z rozkładu normalnego ograniczonego do przedziału [0, 1]."""

    mu = 0.5
    sigma = 0.1
    lower_bound = 0.0
    upper_bound = 1.0

    results = []
    while len(results) < size:
        # Generowanie jednej próbki
        sample = np.random.normal(loc=mu, scale=sigma)
        
        # Sprawdzenie, czy próbka jest w zakresie
        if lower_bound <= sample <= upper_bound:
            results.append(sample)
            
    return np.array(results)


def gen_histogram(dane, nazwa_pliku, nazwa_rozk_):
    """Generuje i zapisuje do pliku opisy przedziałów oraz LICZBĘ WYSTĄPIEŃ."""
    
    # 1. Obliczenie histogramu za pomocą numpy.histogram
    counts, bin_edges = np.histogram(dane, bins=NUMBER_OF_BINS_HISTOGRAM)
    counts = counts.astype(str) # Zamieniamy na stringi, aby połączyć z opisami

    # 2. Tworzenie opisów przedziałów w formacie tekstowym [a, b]
    opisy_przedzialow = []

    # Ustalamy precyzję formatowania liczb zmiennoprzecinkowych
    precyzja = 2
    
    # Tworzymy listę opisów, aby uzyskać format '[a, b]' 
    # np. [0.000, 0.001], [0.001, 0.002], ... 
    for i in range(len(bin_edges) - 1):
        # Formatowanie granic przedziału
        dolny = f"{bin_edges[i]:.{precyzja}f}"
        gorny = f"{bin_edges[i+1]:.{precyzja}f}"
        
        # Opis przedziału [dolny, gorny)
        opis = f"[{dolny}, {gorny})" 
        opisy_przedzialow.append(opis)

        
    # Zamiana list na tablice numpy
    naglowek = f"PRZEDZIAL\tLICZBA_WYSTAPIEN"
    
    # 3. Połączenie danych w jedną macierz (Opis Przedziału, Liczba Wystąpień)
    # Musimy połączyć stringi z liczbami. Robimy to ręcznie (nie używając np.column_stack) 
    # ze względu na różne typy danych.
    
    # Tworzymy tablicę stringów (tekstu)
    dane_do_zapisu = []
    for opis, count in zip(opisy_przedzialow, counts):
        dane_do_zapisu.append(f"{opis}\t{count}")
    
    # 4. Zapis do pliku
    with open(nazwa_pliku, 'w') as f:
        f.write(naglowek + '\n')
        # Zapis danych (Opis \t Liczba_Wystąpień)
        for opis, count_str in zip(opisy_przedzialow, counts):
            f.write(f"{opis}\t{count_str}\n")

    print(f"Dane histogramu dla zapisane do pliku: {nazwa_pliku}")




def gen_circle(number_of_samples, radius):
    r = radius
    points_in_circle = 0
    points = 0

    # Tutaj symulacja zlicza punkty
    for i in range(number_of_samples):
        x = np.random.uniform(-r, r)
        y = np.random.uniform(-r, r)

        if x**2 + y**2 <= r**2:
            points_in_circle += 1
        points += 1

    # Obliczenia na podstawie symulacji
    szer_kwadratu = 2 * r # Szerokość boku to 2R (od -R do R)
    pole_kwadratu = 4 * r ** 2 
    
    stosunek_punktow = points_in_circle / points
    obliczone_pole_kola = pole_kwadratu * stosunek_punktow

    pole_kola_standardowe = math.pi * r ** 2
    
    roznica = obliczone_pole_kola - pole_kola_standardowe
    blad_wzgledny = abs(roznica) / pole_kola_standardowe
    dokladnosc = (1 - blad_wzgledny) * 100

    # Dane do zwrócenia/zapisu
    wyniki_numeryczne = {
        "W_KOLE": points_in_circle,           # W
        "ALL": points,                        # N
        "szer_kwadratu": szer_kwadratu,       # szer. kwadratu
        "prom_kola": r,                       # prom. koła
        "Pole_kwadratu": pole_kwadratu,       # Pole kwadratu
        "Stosunek_punktow": stosunek_punktow, # Stosunek punktów
        "Obliczone_pole": obliczone_pole_kola, # Obliczone pole koła
        "Pole_standardowe": pole_kola_standardowe, # Pole koła (standardowe)
        "Roznica": roznica,                   # Różnica
        "Blad": blad_wzgledny,                # Błąd (względny)
        "Dokladnosc": dokladnosc              # Dokładność (%)
    }

    print("\n--- Wyniki numeryczne Eksperymentu Monte Carlo ---")
    print(f"Estymowane Pole Koła: {obliczone_pole_kola:.6f}")
    
    # Zwrócenie wyników do funkcji głównej do zapisu
    return wyniki_numeryczne


def save_monte_carlo_summary(filename, results):
    
   
    
    # 2. Definicja danych do zapisu w tej samej kolejności
    dane = [
        results["W_KOLE"], 
        results["ALL"], 
        results["szer_kwadratu"], 
        results["prom_kola"], 
        results["Pole_kwadratu"], 
        results["Stosunek_punktow"], 
        results["Obliczone_pole"], 
        results["Pole_standardowe"], 
        results["Roznica"], 
        results["Blad"], 
        results["Dokladnosc"]
    ]
    
    # 3. Formatowanie danych do postaci tekstowej (string)
    # Ręczne formatowanie eliminuje problem z formatem procentowym '%%'.
    dane_sformatowane = [
        f"{dane[0]:d}",        # W (int)
        f"{dane[1]:d}",        # N (int)
        f"{dane[2]:.0f}",      # szer. kwadratu (int/float bez miejsc)
        f"{dane[3]:.0f}",      # prom. koła (int/float bez miejsc)
        f"{dane[4]:.0f}",      # Pole kwadratu (int/float bez miejsc)
        f"{dane[5]:.3f}",      # Stosunek punktów (3 miejsca po przecinku)
        f"{dane[6]:.8f}",      # Obliczone pole koła (3 miejsca po przecinku)
        f"{dane[7]:.8f}",      # Pole koła (standardowe) (8 miejsc)
        f"{dane[8]:.6f}",      # Różnica (6 miejsc)
        f"{dane[9]:.8f}",      # Błąd (8 miejsc)
        f"{dane[10]:.2f}%"     # Dokładność (2 miejsca, dodajemy znak %)
    ]


    dane_linia = "\t".join(dane_sformatowane)

    # 5. Zapis do pliku
    try:
        with open(filename, 'a') as f:
            f.write(dane_linia + '\n')
        print(f"Podsumowanie Monte Carlo zapisane do pliku: {filename}")
    except Exception as e:
        print(f"Błąd zapisu pliku: {e}")



if __name__ == "__main__":


    np.random.seed(42) # Ustalamy ziarno dla powtarzalności wyników

    #zad 1 twprzenie generowanie rozkladu jednostajnego
    samples = gen_uniform_distribution(NUMBER_OF_SAMPLES)
    gen_histogram(samples,PLIK_ROZKLAD_NORMALNY, "Rozklad Jednostajny")



    #zad 2 generowanie rozkladu normalnego

    samples = generate_truncated_normal(NUMBER_OF_SAMPLES)
    gen_histogram(samples,PLIK_ROZKLAD_GAUSSA, "Rozklad Gausa")


    #ZAD 3 generowanie punktów w kole dla n punktow min(1000) max (1000000)

    circle_data = gen_circle(1000, RADIUS)
    save_monte_carlo_summary("circle.txt", circle_data)

    circle_data = gen_circle(10000, RADIUS)
    save_monte_carlo_summary("circle.txt", circle_data)

    circle_data = gen_circle(100000, RADIUS)
    save_monte_carlo_summary("circle.txt", circle_data)

    circle_data = gen_circle(NUMBER_OF_SAMPLES, RADIUS)
    save_monte_carlo_summary("circle.txt", circle_data)