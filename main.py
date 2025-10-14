import numpy as np
import math
from parameters import NUMBER_OF_SAMPLES, NUMBER_OF_BINS_HISTOGRAM, PLIK_ROZKLAD_NORMALNY,PLIK_ROZKLAD_GAUSSA, RADIUS



def gen_uniform_distribution(number_of_samples):
    return np.random.uniform(0, 1, number_of_samples)

def gen_normal_distribution(number_of_samples):
    return np.random.normal(0, 1, number_of_samples)

def gen_histogram(data, number_of_bins,filename):
     # 1. Obliczenie histogramu za pomocą numpy.histogram
    # 'counts' to LICZBA WYSTĄPIEŃ (liczebność, częstość absolutna) w każdym binie.
    counts, bin_edges = np.histogram(data, bins=number_of_bins)
    
    # 2. Wyznaczenie środka każdego binu
    bin_centers = (bin_edges[:-1] + bin_edges[1:]) / 2
    
    # 3. Połączenie danych w jedną macierz (Środek Binu, Liczba Wystąpień)
    data_to_save = np.column_stack((bin_centers, counts))
    
    # 4. Zapis do pliku
    save_to_file(filename, data_to_save)

    print(f"Dane histogramu (środek binu i liczba wystąpień) zapisane do pliku: {filename}")


def save_to_file(filename, data):
     np.savetxt(
            filename,
            data,
            fmt=['%.6f', '%d'],  
            delimiter='\t',
            header='Liczba\tWystapienia',
        )


def gen_circle(number_of_samples, radius):
    r = radius
    points_in_circle = 0
    points = 0

    output_data = np.zeros((number_of_samples, 3))


    for i in range(number_of_samples):
        x = np.random.uniform(-r, r)
        y = np.random.uniform(-r, r)

        if x**2 + y**2 <= r**2:
            points_in_circle += 1
            in_circle = 1
        else:
            in_circle = 0

        points += 1
        output_data[i] = [x, y, in_circle]

    field_of_square = 4 * r ** 2 
    estimated_field_of_circle = field_of_square * (points_in_circle / points)

    real_field_of_circle = math.pi * r ** 2

    print("\n--- Wyniki numeryczne Eksperymentu Monte Carlo (R={}) ---".format(r))
    print("Liczba punktów wylosowanych:      {}".format(points))
    print("Liczba punktów w kole:            {}".format(points_in_circle))
    print("Estymowane Pole Koła:             {:.6f}".format(estimated_field_of_circle))
    print("Rzeczywiste Pole Koła (pi*R^2):   {:.6f}".format(real_field_of_circle))
    print("Błąd względny:                   {:.4f} %".format(
        abs(estimated_field_of_circle - real_field_of_circle) / real_field_of_circle * 100))

    return output_data




if __name__ == "__main__":

    #zad 1 
    samples = gen_uniform_distribution(NUMBER_OF_SAMPLES)
    gen_histogram(samples, NUMBER_OF_BINS_HISTOGRAM, PLIK_ROZKLAD_NORMALNY)


    # samples = gen_normal_distribution(NUMBER_OF_SAMPLES)
    # save_to_file(PLIK_ROZKLAD_GAUSSA, samples)

    # circle_data = gen_circle(NUMBER_OF_SAMPLES, RADIUS)
    # save_to_file("circle_data.txt", circle_data)