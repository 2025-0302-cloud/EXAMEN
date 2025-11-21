
print("Restaurante")
productos = ["Pollo a la plancha", "Arroz con habichuelas", "Ensalada mixta", "Sancocho", "Hamburguesa", "Espaguetis", "Pollo a la miel", "Papas fritas", "Jugo", "Batida"]
precios = [200, 150, 250, 230, 300, 350, 220, 100, 50, 80]
ventas = [0] * 10

print("Menu del restaurante")
for i in range(10):
    print(f"{i+1}. {productos[i]} - ${precios[i]}")

for i in range(10):
    print(productos[i], ":", precios[i])
    cantidad = int(input("Cuanto vendio?: "))
    ventas[i] = cantidad

total = 0
print("Resumen de ventas:")
for i in range(10):
    if ventas[i] > 0:
        print(productos[i], ":", ventas[i])
        total += ventas[i] * precios[i]

print("Total de ventas:", total)
