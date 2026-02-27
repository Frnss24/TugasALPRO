films = [
    {"judul": "Avengers", "rating": 8.5},
    {"judul": "Batman", "rating": 7.9},
    {"judul": "Inception", "rating": 8.8},
    {"judul": "Joker", "rating": 8.4}
]

def quick_sort_desc(arr):
    if len(arr) <= 1:
        return arr
    
    pivot = arr[len(arr) // 2]["rating"]
    
    left = [x for x in arr if x["rating"] > pivot]
    middle = [x for x in arr if x["rating"] == pivot]
    right = [x for x in arr if x["rating"] < pivot]
    
    return quick_sort_desc(left) + middle + quick_sort_desc(right)

print("Sebelum sorting:")
for film in films:
    print(film["judul"], "-", film["rating"])


sorted_films = quick_sort_desc(films.copy())

print("\nSetelah Quick Sort (rating tertinggi → terendah):")
for film in sorted_films:
    print(film["judul"], "-", film["rating"])