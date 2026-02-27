films = [
    {"judul": "Avengers", "rating": 8.5},
    {"judul": "Batman", "rating": 7.9},
    {"judul": "Inception", "rating": 8.8},
    {"judul": "Joker", "rating": 8.4}
]

def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i]["rating"] < right[j]["rating"]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result

print("Sebelum sorting:")
for film in films:
    print(film["judul"], "-", film["rating"])


sorted_films = merge_sort(films.copy())

print("\nSetelah Merge Sort (rating terendah → tertinggi):")
for film in sorted_films:
    print(film["judul"], "-", film["rating"])