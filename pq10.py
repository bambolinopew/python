import random

students = [
    "Ayesha", "Rahim", "Nusrat", "Karim", "Sara",
    "John", "Maria", "Rafi", "Tania", "David"
]

random.shuffle(students)

team1 = students[:5]
team2 = students[5:]

print("Team 1:")
for i, name in enumerate(team1, start=1):
    print(f"{i}. {name}")

print("\nTeam 2:")
for i, name in enumerate(team2, start=1):
    print(f"{i}. {name}")
