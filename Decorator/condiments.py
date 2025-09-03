# condiments.py
# Contiene el Decorador Abstracto y los Decoradores Concretos.

from abc import ABC, abstractmethod
from beverages import Beverage
from beverages import TALL, GRANDE, VENTI


# --- Decorador Abstracto ---
class CondimentDecorator(Beverage, ABC):
    """
    Clase base para los decoradores de condimentos.
    Hereda de Beverage para tener el mismo tipo.
    Mantiene una referencia a la bebida que está envolviendo.
    """
    def __init__(self, beverage: Beverage):
        self._beverage = beverage

    def get_size(self) -> str:
        return self._beverage.get_size()  # delega al envuelto

    def set_size(self, size: str):
        self._beverage.set_size(size)  # delega al envuelto

    @abstractmethod
    def get_description(self) -> str:
        pass

# --- Decoradores Concretos ---
class Milk(CondimentDecorator):
    """
    Decorador para añadir Leche a una bebida.
    """
    def get_description(self) -> str:
        return self._beverage.get_description() + ", Leche"

    def cost(self) -> float:
        return self._beverage.cost() + 0.10

class Mocha(CondimentDecorator):
    """
    Decorador para añadir Mocha a una bebida.
    """
    def get_description(self) -> str:
        return self._beverage.get_description() + ", Mocha"

    def cost(self) -> float:
        return self._beverage.cost() + 0.20 
    
class Soy(CondimentDecorator):
    def get_description(self) -> str:
        return self._beverage.get_description() + ", Soja"

    def cost(self) -> float:
        base_cost = self._beverage.cost()
        size = self.get_size()  # esto funciona si la bebida base tiene tamaño correcto

        if size == TALL:
            return base_cost + 0.10
        elif size == GRANDE:
            return base_cost + 0.15
        elif size == VENTI:
            return base_cost + 0.20
        else:
            return base_cost

class Whip(CondimentDecorator):
    """
    Decorador para añadir Crema a una bebida.
    """
    def get_description(self) -> str:
        return self._beverage.get_description() + ", Crema"

    def cost(self) -> float:
        return self._beverage.cost() + 0.10 

class Caramel(CondimentDecorator):
    """
    Decorador para añadir caramelo a una bebida
    """
    def get_description(self) -> str:
        return self._beverage.get_description() + ", Caramelo"
    
    def cost(self) -> float:
        return self._beverage.cost() + 0.20 
        
# condiments.py (agregar al final)
from collections import Counter

class PrettyCondiment(CondimentDecorator):
    """
    Decorador de presentación que agrupa repeticiones de condimentos en 'Double', 'Triple', etc.
    Solo cambia la descripción, no el costo.
    """
    def get_description(self) -> str:
        desc = self._beverage.get_description()
        parts = [x.strip() for x in desc.split(",")]

        base = parts[0]
        condiments = parts[1:]

        if not condiments:
            return base

        counter = Counter(condiments)
        new_parts = []
        for cond, count in counter.items():
            if count == 1:
                new_parts.append(cond)
            elif count == 2:
                new_parts.append(f"Double {cond}")
            elif count == 3:
                new_parts.append(f"Triple {cond}")
            else:
                new_parts.append(f"{count}x {cond}")

        return base + ", " + ", ".join(new_parts)

    def cost(self) -> float:
        return self._beverage.cost()  # no tocamos el costo