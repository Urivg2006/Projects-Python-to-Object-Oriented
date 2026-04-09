# Test cotxe.py
from vehicles import cotxe
cotxe1=cotxe("Tesla", "Model x",'20"', 5, 1020, "blanc" ,"electric", "90 kWh")
# 
print(cotxe1.marca)
cotxe2=cotxe("kia", "EV6",'20"', 5 , 565,"vermell","electric","77,4 kwh")
print(cotxe2.marca)

cotxe1.mostrar()
cotxe1.canvi_color("Negre")
cotxe1.mostrar()
cotxe1.canvi_combustible("80kwh")
cotxe1.mostrar()
cotxe2.mostrar()
cotxe2.canvi_color("blau")
cotxe2.mostrar()
cotxe2.canvi_combustible("90kwh")
cotxe2.mostrar()
