import math
from math import ceil

area_pintura = 15.5
latas_necessarias = ceil(area_pintura / 5) # Cada lata pinta 5m

if latas_necessarias > 2:
    print(f"Você precisará comprar {latas_necessarias} latas. Ficará caro!")
else:
    print(f"Compre {latas_necessarias} latas. Orçamento dentro do esperado.")