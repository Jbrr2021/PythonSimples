name = input("Digite o nome do filme:\n ")
yearLauch = int(input("Digite o ano de lançamento do filme:\n "))
noteMovie = float(input("Digite a nota do filme:\n "))

print("Dados do filme:")
print("=====================")
# Alternatva
print("Nome do filme: " + name)
print("Ano de lançamento: ", yearLauch)
print("Nota do filme: ", noteMovie)

# Alternativa
print("Nome do filme:", name, " Ano de lançamento:", yearLauch, " Nota do filme:", noteMovie)

# Alternativa
print(f"Nome do filme: {name}\n"
      f"Ano de lançamento: {yearLauch}\n"
      f"Nota do filme: {noteMovie}"
      )