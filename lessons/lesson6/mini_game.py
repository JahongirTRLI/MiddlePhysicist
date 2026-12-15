class Potion:
    def __init__(self, name, weight, price):
        self.name = name
        self.weight = weight
        self.price = price

    def __str__(self):
        return f"Зелье {self.name} ({self.weight} кг, {self.price} монет)"



class Satchel:
    def __init__(self, max_weight, max_items):
        self.potions = []
        self.max_weight = max_weight
        self.max_items = max_items

    def add_potion(self, potion):
        self.potions.append(potion)

    def total_weight(self):
        sum = 0
        for p in self.potions:
            sum += p.weight

        return sum

class Alchemist:
    def __init__(self, name, coins, max_weight, max_items):
        self.name = name
        self.coins = coins
        self.satchel = Satchel(max_weight, max_items)


    def __str__(self):
        return f"Name: {self.name}. Coins: {self.coins}. Satchel = {self.satchel.potions}"

if __name__ == "__main__":
    z1 = Potion('ловкость', 1, 100)
    z2 = Potion('сила', 0.5, 75)
    z3 = Potion('интеллект', 0.5, 75)
    z4 = Potion('магия', 0.5, 75)

    smk = Satchel(1000, 20)

    smk.add_potion(z1)
    smk.add_potion(z2)
    smk.add_potion(z3)
    smk.add_potion(z4)

    print(smk.total_weight())





