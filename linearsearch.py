# Data film (judul & rating)
films = [
    {"judul": "Avengers", "rating": 8.5},
    {"judul": "Batman", "rating": 7.9},
    {"judul": "Inception", "rating": 8.8},
    {"judul": "Joker", "rating": 8.4}
]


def linear_search(films, target):
    for i in range(len(films)):
        if films[i]["judul"].lower() == target.lower():
            return i
    return -1


# Demonstrasi
target = "Inception"

print("Mencari film:", target)

index = linear_search(films, target)

if index != -1:
    print("Film ditemukan di index", index)
    print("Detail:", films[index])
else:
    print("Film tidak ditemukan")