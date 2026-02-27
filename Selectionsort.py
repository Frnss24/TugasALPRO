# Data film (judul & rating)
films = [
    {"judul": "Batman", "rating": 7.9},
    {"judul": "Avengers", "rating": 8.5},
    {"judul": "Inception", "rating": 8.8},
    {"judul": "Joker", "rating": 8.4}
]


def selection_sort_by_title(films):
    n = len(films)
    
    for i in range(n):
        min_idx = i
        
        for j in range(i + 1, n):
            # Bandingkan berdasarkan judul (A-Z)
            if films[j]["judul"] < films[min_idx]["judul"]:
                min_idx = j
        
        # Tukar posisi
        films[i], films[min_idx] = films[min_idx], films[i]
    
    return films


# Demonstrasi
print("Sebelum sorting:")
for film in films:
    print(film["judul"], "-", film["rating"])


sorted_films = selection_sort_by_title(films.copy())

print("\nSetelah Selection Sort (berdasarkan judul A-Z):")
for film in sorted_films:
    print(film["judul"], "-", film["rating"])