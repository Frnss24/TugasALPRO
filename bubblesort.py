# Data film (judul & rating)
films = [
    {"judul": "Avengers", "rating": 8.5},
    {"judul": "Batman", "rating": 7.9},
    {"judul": "Inception", "rating": 8.8},
    {"judul": "Joker", "rating": 8.4}
]


def bubble_sort(films):
    n = len(films)
    
    for i in range(n):
        for j in range(0, n - i - 1):
            # Bandingkan berdasarkan rating
            if films[j]["rating"] > films[j + 1]["rating"]:
                # Tukar posisi
                films[j], films[j + 1] = films[j + 1], films[j]
    
    return films


# Demonstrasi
print("Sebelum sorting:")
for film in films:
    print(film["judul"], "-", film["rating"])


sorted_films = bubble_sort(films.copy())

print("\nSetelah Bubble Sort (berdasarkan rating):")
for film in sorted_films:
    print(film["judul"], "-", film["rating"])