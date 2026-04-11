from enum import Enum


class LocoTypeEnum(Enum):
    P = "Пассажирский"
    F = "Товарный"


class LocoOrderEnum(Enum):
    SE = "серия"
    IY = "Год ввода в эксплуатацию"
    RY = "Год вывода из эксплуатации"
    NN = "Народное прозвище"
    TY = "Тип"
    AX = "Осевая конфигурация"
    SP = "Скорость"
    PO = "Мощность"
    WE = "Вес"  # noqa: RUF001
    FA = "Фабрика"
