from abc import ABC, abstractmethod


class Attacker(ABC):
    @abstractmethod
    def attack(self, unit):
        ...


class Moveable(ABC):
    @abstractmethod
    def move(self, x, y):
        ...


class GameObject(ABC):
    def __init__(self, obj_id, name, x, y):
        # id теперь передаётся извне, а не создаётся внутри
        self._id = obj_id
        self._name = name
        self._x = x
        self._y = y

    def get_id(self):
        return self._id

    def get_name(self):
        return self._name

    def get_x(self):
        return self._x

    def get_y(self):
        return self._y

    @abstractmethod
    def describe(self):
        ...


class Building(GameObject):
    def __init__(self, obj_id, name, x, y):
        super().__init__(obj_id, name, x, y)
        self._built = False

    def is_built(self):
        return self._built

    def finish_construction(self):
        self._built = True


class Unit(GameObject):
    def __init__(self, obj_id, name, x, y, hp):
        super().__init__(obj_id, name, x, y)
        self._hp = hp

    def is_alive(self):
        return self._hp > 0

    def get_hp(self):
        return self._hp

    def receive_damage(self, damage):
        self._hp -= damage


class Archer(Unit, Attacker, Moveable):
    def __init__(self, obj_id, name, x, y, hp):
        super().__init__(obj_id, name, x, y, hp)

    def attack(self, unit):
        unit.receive_damage(10)
        print(f"{self.get_name()} attacks {unit.get_name()}")

    def move(self, x, y):
        self._x = x
        self._y = y
        print(f"{self.get_name()} moves to ({x}, {y})")

    def describe(self):
        return f"Archer[{self.get_id()}] {self.get_name()} at ({self.get_x()}, {self.get_y()}), hp={self.get_hp()}"


class Fort(Building, Attacker):
    def __init__(self, obj_id, name, x, y):
        super().__init__(obj_id, name, x, y)

    def attack(self, unit):
        unit.receive_damage(20)
        print(f"{self.get_name()} fires cannons at {unit.get_name()}")

    def describe(self):
        return f"Fort[{self.get_id()}] {self.get_name()} at ({self.get_x()}, {self.get_y()}), built={self.is_built()}"


class MobileHouse(Building, Moveable):
    def __init__(self, obj_id, name, x, y):
        super().__init__(obj_id, name, x, y)

    def move(self, x, y):
        self._x = x
        self._y = y
        print(f"{self.get_name()} rolls to ({x}, {y})")

    def describe(self):
        return f"MobileHouse[{self.get_id()}] {self.get_name()} at ({self.get_x()}, {self.get_y()})"