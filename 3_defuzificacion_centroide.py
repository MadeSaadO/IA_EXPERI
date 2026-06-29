# Valores y sus grados de pertenencia
valores = [10, 20, 30]
grados = [0.2, 0.5, 0.8]

# Formula del centroide: (Sum mu(x)*x) / (Sum mu(x))
numerador = sum(mu * x for mu, x in zip(grados, valores))
denominador = sum(grados)
centroide = numerador / denominador

print("Valores:", valores)
print("Grados de pertenencia:", grados)
print(f"Valor defuzificado (centroide): {centroide:.2f}")
