from dataclasses import dataclass

@dataclass
class person():
    height : float = 0.0
    weight : float = 0.0
    bmi : float = 0.0

people = [person() for index in range(5)]

# Assign height and weight to each index in the array
people[0].height = 1.75
people[0].weight = 70.5

people[1].height = 1.62
people[1].weight = 55.8

people[2].height = 1.88
people[2].weight = 95.2

people[3].height = 1.70
people[3].weight = 82.3

people[4].height = 1.80
people[4].weight = 68.0

# Calculate BMI and display each record
for index in range(5):
    people[index].bmi = round(people[index].weight / (people[index].height ** 2), 2)
    print(f"Person {index}: {people[index]}")
