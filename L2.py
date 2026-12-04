from abc import ABC, abstractmethod

class Attacker(ABC):
    @abstractmethod
    def attack(self, unit):
        pass

class Moveable(ABC):
    @abstractmethod
    def move(self, x, y):
        pass

class GameObject(ABC):
    @abstractmethod
    def __init__(self, object_id: int, name: str, x: int, y: int):
        self._id = object_id
        self._name = name
        self._x = x
        self._y = y
    def getId(self) -> int:
        return self._id
    def getName(self) -> str:
        return self._name
    def getX(self) -> int:
        return self._x
    def getY(self) -> int:
        return self._y

class Unit(GameObject):
    def __init__(self, object_id: int, name: str, x: int, y: int, hp: float):
        super().__init__(object_id, name, x, y)
        self._hp = max(0.0, hp)
    def isAlive(self) -> bool:
        return self._hp > 0
    def getHp(self) -> float:
        return self._hp
    def receiveDamage(self, damage: float):
        if self.isAlive() and damage > 0:
            self._hp = max(0.0, self._hp - damage)

class Archer(Unit, Attacker, Moveable):
    def __init__(self, object_id: int, name: str, x: int, y: int, hp: float, damage: float):
        super().__init__(object_id, name, x, y, hp)
        self._damage = max(0.0, damage)
    def attack(self, unit: Unit):
        if self.isAlive() and unit.isAlive():
            unit.receiveDamage(self._damage)
    def move(self, x: int, y: int):
        if self.isAlive():
            self._x = x
            self._y = y

class Building(GameObject):
    def __init__(self, object_id: int, name: str, x: int, y: int, built: bool = False):
        super().__init__(object_id, name, x, y)
        self._built = built
    def isBuilt(self) -> bool:
        return self._built
    def build(self):
        self._built = True

class Fort(Building, Attacker):
    def __init__(self, object_id: int, name: str, x: int, y: int, damage: float, built: bool = False):
        super().__init__(object_id, name, x, y, built)
        self._damage = max(0.0, damage)
    def attack(self, unit: Unit):
        if self.isBuilt() and unit.isAlive():
            unit.receiveDamage(self._damage)

class MobileHouse(Building, Moveable):
    def move(self, x: int, y: int):
        if self.isBuilt():
            self._x = x
            self._y = y
#ПРОВЕРКА
archer1 = Archer(1, "Лучник 1", 0, 0, 100, 20)
archer2 = Archer(2, "Лучник 2", 5, 5, 100, 15)

archer1.attack(archer2)
print("Здоровье второго лучника:", archer2.getHp())

archer1.move(3, 4)
print("Координаты первого лучника:", archer1.getX(), archer1.getY())

fort = Fort(3, "Форт", 10, 10, 30)
fort.build()
fort.attack(archer2)
print("Здоровье второго лучника:", archer2.getHp())

house = MobileHouse(4, "Дом", 0, 0)
house.build()
house.move(7, 8)
print("Координаты дома:", house.getX(), house.getY())