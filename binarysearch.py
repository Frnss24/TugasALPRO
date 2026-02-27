# Data film (judul & rating)
films = [
    {"judul": "Avengers", "rating": 8.5},
    {"judul": "Batman", "rating": 7.9},
    {"judul": "Inception", "rating": 8.8},
    {"judul": "Joker", "rating": 8.4}
]

# Step 1: Urutkan dulu berdasarkan judul
films_sorted = sorted(films, key=lambda x: x["judul"])


def binary_search(films, target):
    left = 0
    right = len(films) - 1

    while left <= right:
        mid = (left + right) // 2
        mid_title = films[mid]["judul"].lower()

        if mid_title == target.lower():
            return mid
        elif mid_title < target.lower():
            left = mid + 1
        else:
            right = mid - 1

    return -1


# Demonstrasi
target = "Joker"

print("Data setelah diurutkan (A-Z):")
for film in films_sorted:
    print(film["judul"], "-", film["rating"])

print("\nMencari film:", target)

index = binary_search(films_sorted, target)

if index != -1:
    print("Film ditemukan di index", index)
    print("Detail:", films_sorted[index])
else:
    print("Film tidak ditemukan")