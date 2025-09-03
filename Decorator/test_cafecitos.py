import pytest
from beverages import *
from condiments import *

print("###-----Nivel1-----###")

def test_espresso_simple():
    beverage = Espresso()
    assert beverage.get_description() == "Espresso"
    assert beverage.cost() == pytest.approx(1.99)

def test_darkroast_with_condiments():
    beverage = DarkRoast()
    beverage.set_size(GRANDE)  # Seteamos tamaño antes de agregar condimentos
    beverage = Mocha(beverage)
    beverage = Mocha(beverage)
    beverage = Whip(beverage)
    assert beverage.get_description() == "Café Dark Roast, Mocha, Mocha, Crema"
    assert beverage.cost() == pytest.approx(0.99 + 0.20*2 + 0.10, 0.001)

def test_houseblend_with_condiments():
    beverage = HouseBlend()
    beverage.set_size(GRANDE)  # Seteamos tamaño antes de envolver
    beverage = Soy(beverage)
    beverage = Mocha(beverage)
    beverage = Whip(beverage)
    assert beverage.get_description() == "Café de la Casa, Soja, Mocha, Crema"
    # Soy suma según GRANDE = 0.15
    assert beverage.cost() == pytest.approx(0.89 + 0.15 + 0.20 + 0.10, 0.001)

def test_caramel_multiple():
    beverage = Espresso()
    beverage.set_size(TALL)  # Opcional, TALL por defecto
    beverage = Caramel(beverage)
    beverage = Caramel(beverage)
    assert beverage.get_description() == "Espresso, Caramelo, Caramelo"
    assert beverage.cost() == pytest.approx(1.99 + 0.20*2, 0.001)

def test_mixed_condiments():
    beverage = Espresso()
    beverage.set_size(GRANDE)  # Seteamos tamaño antes de envolver
    beverage = Mocha(beverage)
    beverage = Mocha(beverage)
    beverage = Soy(beverage)
    assert beverage.get_description() == "Espresso, Mocha, Mocha, Soja"
    # Soy suma según GRANDE = 0.15
    assert beverage.cost() == pytest.approx(1.99 + 0.20*2 + 0.15, 0.001)

def test_house_blend_venti_soycondiments():
    base = HouseBlend()
    base.set_size(VENTI)
    beverage_venti = Soy(base)
    # Soy suma según VENTI = 0.20
    assert beverage_venti.cost() == pytest.approx(0.89 + 0.20, 0.001)
    assert beverage_venti.get_size() == VENTI

def test_pretty_print_condiment():
    """
    Verifica que PrettyCondiment transforme repeticiones de condimentos en 'Double', 'Triple', etc.
    """
    base = Espresso()
    base.set_size(VENTI)
    base = Mocha(base)
    base = Mocha(base)
    base = Soy(base)

    # Aplicamos el decorador de presentación
    pretty_beverage = PrettyCondiment(base)
    
    # La descripción debe mostrar 'Double Mocha'
    assert pretty_beverage.get_description() == "Espresso, Double Mocha, Soja"
    
    # El costo debe mantenerse igual al original
    expected_cost = 1.99 + 0.20*2 + 0.20 
    assert pretty_beverage.cost() == pytest.approx(expected_cost, 0.001)