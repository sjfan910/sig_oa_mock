"""
Georgia Institute of Technology - CS1301
Homework 10 - Object Oriented Programming
"""

#########################################

class AquaticAnimal:
    def __init__(self, name, animal_type, habitats, diet, weight,
                 health=50, happiness=3, is_endangered=False):
        self.name = name
        self.animal_type = animal_type
        self.habitats = habitats
        self.diet = diet
        self.weight = weight
        self.health = health
        self.happiness = happiness
        self.is_endangered = is_endangered

    def feed(self, food):
        key = food.lower()
        if key in self.diet:
            self.weight += self.diet[key] * 0.01
            self.health = min(self.health + 10, 100)
            self.happiness = min(self.happiness + 1, 5)
            return "Yum..."
        self.health = max(self.health - 10, 0)
        self.happiness = max(self.happiness - 1, 1)
        return f"{food} is not in {self.name}'s diet."

    def play(self, playground):
        if playground.lower() in self.habitats:
            self.weight = round(self.weight * 0.9, 2)
            self.health = min(self.health + 10, 100)
            self.happiness = min(self.happiness + 1, 5)
            return f"{self.name} is having an extremely joyful time at {playground}."
        self.health = max(self.health - 15, 0)
        self.happiness = max(self.happiness - 1, 1)
        return f"{self.name} can't play in {playground}."

    def find_companion(self, animals):
        companions = []
        for candidate in animals:
            if candidate is self or candidate == self:
                continue
            is_prey = candidate.animal_type in self.diet
            is_predator = self.animal_type in candidate.diet
            shares_habitat = False
            for habitat in candidate.habitats:
                if habitat in self.habitats:
                    shares_habitat = True
                    break
            if (not is_prey and not is_predator
                    and candidate.happiness > 1 and shares_habitat):
                companions.append(candidate.name)
        return companions

    def compete_for_food(self, other, food, num):
        if self == other:
            return "Very self-accomplishing."

        key = food.lower()
        if key not in self.diet or key not in other.diet:
            return "Not interested in competition..."

        # Predator / prey case
        predator, prey = None, None
        if other.animal_type in self.diet:
            predator, prey = self, other
        elif self.animal_type in other.diet:
            predator, prey = other, self

        if predator is not None:
            if num <= 0.5:
                prey.happiness = max(prey.happiness - 1, 1)
                predator.feed(food)
                return "Phew, still living."
            predator.feed(prey.animal_type)
            predator.feed(food)
            return prey

        # Strength contest
        self_strength = self.weight + self.health + self.happiness
        other_strength = other.weight + other.health + other.happiness
        if self_strength == other_strength:
            return "Oh no, it's a tie!"
        if self_strength > other_strength:
            winner, loser = self, other
        else:
            winner, loser = other, self
        winner.feed(food)
        loser.happiness = max(loser.happiness - 1, 1)
        return f"{winner.name} gets the food!"

    def __eq__(self, other):
        if not isinstance(other, AquaticAnimal):
            return False
        return self.name == other.name and self.animal_type == other.animal_type

    def __str__(self):
        if self.is_endangered:
            status = 'ENDANGERED'
            message = 'Conservation is important!'
        else:
            status = 'NOT ENDANGERED'
            message = 'Help protect the marine ecosystem!'
        return (f"========={self.name}=========\nAnimal Type: {self.animal_type}"
                f"\nStatus: {status}\nMessage: {message}")

#########################################

class Aquarium:
    def __init__(self, name, freshwater_capacity, saltwater_capacity, cleanliness=10.0):
        self.name = name
        self.freshwater_capacity = freshwater_capacity
        self.saltwater_capacity = saltwater_capacity
        self.cleanliness = cleanliness
        self.freshwater_animals = []
        self.saltwater_animals = []

    def _habitat_list(self, animal):
        """Returns (animal list, capacity) for the animal's habitat, or (None, 0)."""
        if 'saltwater' in animal.habitats:
            return self.saltwater_animals, self.saltwater_capacity
        if 'freshwater' in animal.habitats:
            return self.freshwater_animals, self.freshwater_capacity
        return None, 0

    def add_animal(self, animal):
        animals, capacity = self._habitat_list(animal)
        if animals is not None and len(animals) < capacity:
            if len(animals) == 0 or animal.find_companion(animals):
                animals.append(animal)
                return f"{animal.name} has been added to the aquarium!"
        return f"{animal.name} might not be a great fit for {self.name}..."

    # The PDF names this method add_animals(); keep both names working.
    add_animals = add_animal

    def release_animal(self, animal):
        for animals in (self.freshwater_animals, self.saltwater_animals):
            if animal in animals:
                if animal.is_endangered:
                    return f"{animal.name} is endangered and should stay a little longer."
                animals.remove(animal)
                return f"{animal.name} has been removed from the aquarium."
        return f"{animal.name} is not in the aquarium."

    def clean_aquarium(self):
        self.cleanliness = min(self.cleanliness + 10.0, 100.0)
        for animal in self.freshwater_animals + self.saltwater_animals:
            animal.health = min(animal.health + 5, 100)
            animal.happiness = min(animal.happiness + 1, 5)
        return f"{self.name} has been cleaned. Cleanliness is now {self.cleanliness}."

    def animal_enrichment(self, animalList, foodList):
        for i in range(len(animalList)):
            animal = animalList[i]
            if animal in self.freshwater_animals:
                animals = self.freshwater_animals
            elif animal in self.saltwater_animals:
                animals = self.saltwater_animals
            else:
                print(f"{animal.name} is not in the aquarium.")
                continue
            animal.compete_for_food(animals[0], foodList[i], 0.5)
            animal.play(animal.habitats[0])
        return "Enrichment session completed."

    def __gt__(self, other):
        self_count = len(self.freshwater_animals) + len(self.saltwater_animals)
        other_count = len(other.freshwater_animals) + len(other.saltwater_animals)
        if self_count != other_count:
            return self_count > other_count
        return self.cleanliness > other.cleanliness

    def __str__(self):
        num_animals = len(self.freshwater_animals) + len(self.saltwater_animals)
        return f"{self.name} currently has {num_animals}!"
