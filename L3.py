#Я тут разошлась и решила покреативить, просто в родном городе остался мой корги по кличке Батон :) Тем более на защиты лаб я уже не успеваю из-за переносов, пусть хоть проверка на ИИ вам будет повеселее

from abc import ABC, abstractmethod

# 1. SINGLETON (Одиночка)
# Управление единым трекером здоровья собаки

class DogHealthTracker:
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.energy = 100
        return cls._instance
    def spend_energy(self, amount):
        if amount < 0:
            raise ValueError("Количество энергии не может быть отрицательным")
        self.energy = max(0, self.energy - amount)
    def get_status(self):
        return f"Энергия Батона: {self.energy}/100"

# 2. FACTORY METHOD (Фабричный метод)
# Создание разных видов лакомств для собаки

class DogTreat(ABC):
    @abstractmethod
    def give_treat(self):
        pass

class MeatTreat(DogTreat):
    def give_treat(self):
        print("Батон получил мясное лакомство")

class BoneTreat(DogTreat):
    def give_treat(self):
        print("Батон получил косточку")

class VeggieTreat(DogTreat):
    def give_treat(self):
        print("Батон получил овощное лакомство")

class TreatDispenser(ABC):
    @abstractmethod
    def create_treat(self):
        pass
    def dispense_treat(self):
        treat = self.create_treat()
        treat.give_treat()

class MeatDispenser(TreatDispenser):
    def create_treat(self):
        return MeatTreat()

class BoneDispenser(TreatDispenser):
    def create_treat(self):
        return BoneTreat()

class VeggieDispenser(TreatDispenser):
    def create_treat(self):
        return VeggieTreat()

# 3. ABSTRACT FACTORY (Абстрактная фабрика)
# Создание комплектов амуниции для разных пород собак

class Collar(ABC):
    @abstractmethod
    def put_on(self):
        pass

class Leash(ABC):
    @abstractmethod
    def attach(self):
        pass

class SmallDogCollar(Collar):
    def put_on(self):
        print("Надет маленький ошейник")

class SmallDogLeash(Leash):
    def attach(self):
        print("Пристегнут легкий поводок")

class LargeDogCollar(Collar):
    def put_on(self):
        print("Надет широкий ошейник")

class LargeDogLeash(Leash):
    def attach(self):
        print("Пристегнут прочный поводок")

class DogGearFactory(ABC):
    @abstractmethod
    def create_collar(self):
        pass
    @abstractmethod
    def create_leash(self):
        pass

class SmallDogGearFactory(DogGearFactory):
    def create_collar(self):
        return SmallDogCollar()
    def create_leash(self):
        return SmallDogLeash()

class LargeDogGearFactory(DogGearFactory):
    def create_collar(self):
        return LargeDogCollar()
    def create_leash(self):
        return LargeDogLeash()

# 4. BUILDER (Строитель)
# Поэтапная сборка пакета услуг по уходу за собакой (Груминг)

class GroomingPackage:
    def __init__(self):
        self.services = []
    def add_service(self, service):
        self.services.append(service)
    def __str__(self):
        return ", ".join(self.services)

class GroomingBuilder(ABC):
    def __init__(self):
        self.package = GroomingPackage()
    @abstractmethod
    def build_bath(self):
        pass
    @abstractmethod
    def build_haircut(self):
        pass
    @abstractmethod
    def build_nails(self):
        pass
    def build_perfume(self):
        pass
    def get_result(self):
        return self.package
    def reset(self):
        self.package = GroomingPackage()

class BasicGroomingBuilder(GroomingBuilder):
    def build_bath(self):
        self.package.add_service("Купание")
    def build_haircut(self):
        self.package.add_service("Гигиеническая стрижка")
    def build_nails(self):
        self.package.add_service("Стрижка когтей")

class LuxuryGroomingBuilder(GroomingBuilder):
    def build_bath(self):
        self.package.add_service("Купание с кондиционером")
    def build_haircut(self):
        self.package.add_service("Модельная стрижка")
    def build_nails(self):
        self.package.add_service("Стрижка и шлифовка когтей")
    def build_perfume(self):
        self.package.add_service("Парфюм")

class GroomerDirector:
    def __init__(self, builder):
        self.builder = builder
    def assemble_package(self):
        self.builder.reset()
        self.builder.build_bath()
        self.builder.build_haircut()
        self.builder.build_nails()
        self.builder.build_perfume()

# ПРОВЕРКА РАБОТЫ ВСЕХ ПАТТЕРНОВ

#SINGLETON
print("\nSINGLETON")

tracker1 = DogHealthTracker()
tracker2 = DogHealthTracker()

print("Трекер 1:", tracker1.get_status())
print("Трекер 2:", tracker2.get_status())
print("Один ли это объект:", tracker1 is tracker2)

tracker1.spend_energy(15)
print("Состояние через трекер 2:", tracker2.get_status())

#FACTORY METHOD
print("\nFACTORY METHOD")

meat_dispenser = MeatDispenser()
bone_dispenser = BoneDispenser()
veggie_dispenser = VeggieDispenser()

meat_dispenser.dispense_treat()
bone_dispenser.dispense_treat()
veggie_dispenser.dispense_treat()

#ABSTRACT FACTORY
print("\nABSTRACT FACTORY")

small_factory = SmallDogGearFactory()
small_collar = small_factory.create_collar()
small_leash = small_factory.create_leash()

print("\nКомплект для маленькой собаки:")
small_collar.put_on()
small_leash.attach()

large_factory = LargeDogGearFactory()
large_collar = large_factory.create_collar()
large_leash = large_factory.create_leash()

print("\nКомплект для крупной собаки:")
large_collar.put_on()
large_leash.attach()

#BUILDER
print("\nBUILDER")

basic_builder = BasicGroomingBuilder()
director = GroomerDirector(basic_builder)
director.assemble_package()
basic_package = basic_builder.get_result()

print("\nБазовый пакет:")
print(basic_package)

luxury_builder = LuxuryGroomingBuilder()
director = GroomerDirector(luxury_builder)
director.assemble_package()
luxury_package = luxury_builder.get_result()

print("\nЛюкс-пакет:")
print(luxury_package)