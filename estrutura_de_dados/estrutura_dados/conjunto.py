#Conjuntos

conjunto_a = {1, 2, 3, 4}
conjunto_b = {3, 4, 5, 6}

#União entre dois conjuntos
join = conjunto_a | conjunto_b #sem repetição, não repete os valores . Também pode ser o .union
print(join)

# Intersecção (juntar elementos em cumum, inner join)
inner_join = conjunto_a & conjunto_b
print(inner_join)

# Diferença (elementos que estão no conuntoA, mas não estao no B -- LEFT JOIN ou RIGTH)
left_join = conjunto_a - conjunto_b
print(left_join)

#Elementos que estão em ambos, não são exibidos
full_outer_join = conjunto_a ^ conjunto_b
print(full_outer_join)