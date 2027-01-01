from dataclasses import dataclass


@dataclass
class Sale:
    quantity: int


@dataclass
class Product:
    id: str
    name: str
    sales: list[Sale]
