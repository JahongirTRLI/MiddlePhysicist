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

    def put(self, potion):
        if self.can_store(potion):
            self.potions.append(potion)
            return True
        else:
            return False

    def total_weight(self):
        sum = 0
        for p in self.potions:
            sum += p.weight
        return sum

    def number_of_items(self):
        return len(self.potions)

    def can_store(self, potion):
       return ((self.total_weight() + potion.weight < self.max_weight)
               and (self.max_items > self.number_of_items()))

    def take_out(self, name):
        for i, p in enumerate(self.potions):
            if p.name.lower() == name.lower():
                return self.potions.pop(i)
        return None

    def show_satchel(self):
        for p in self.potions:
            print(p)

    def __len__(self):
        return len(self.potions)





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

    smk = Satchel(4, 5)

    smk.put(z1)
    smk.put(z2)
    smk.put(z3)
    smk.put(z4)

    print("___Посмотрим содержимое___")
    smk.show_satchel()

    print("___Удалим сила___")
    p = smk.take_out('СИЛА')
    print(p)

    print("___Посмотрим содержимое___")
    smk.show_satchel()
    print(len(smk))









