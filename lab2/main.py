from game_objects import Archer, Fort, MobileHouse


def main():
    # id задаём снаружи — кто создаёт объект, тот и назначает идентификатор
    archer = Archer(obj_id="u-001", name="Robin", x=1, y=2, hp=100)
    fort = Fort(obj_id="b-001", name="North Fort", x=10, y=10)
    house = MobileHouse(obj_id="b-002", name="Wheel House", x=5, y=5)

    for obj in (archer, fort, house):
        print(obj.describe())

    # Полиморфизм: Fort и Archer атакуют одинаково — через Attacker.attack(unit)
    attackers = [archer, fort]
    for a in attackers:
        a.attack(archer)

    house.move(7, 8)
    print(house.describe())


if __name__ == "__main__":
    main()