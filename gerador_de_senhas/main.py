from Gerador import Gerador
import string
import secrets


def pedir_tamanho():
    texto = input("Digite o tamanho da senha: ")
    return int(texto)


def pedir_categorias():
    categorias = []

    if input("Incluir letras minúsculas? (s/n): ").lower() == "s":
        categorias.append(string.ascii_lowercase)

    if input("Incluir letras maiúsculas? (s/n): ").lower() == "s":
        categorias.append(string.ascii_uppercase)

    if input("Incluir números? (s/n): ").lower() == "s":
        categorias.append(string.digits)

    if input("Incluir símbolos? (s/n): ").lower() == "s":
        categorias.append(string.punctuation)

    return categorias


if __name__ == "__main__":
    tamanho = pedir_tamanho()
    categorias = pedir_categorias()

    if not categorias:
        print("Você precisa escolher pelo menos 1 categoria.")
    elif tamanho < len(categorias):
        print(f"O tamanho ({tamanho}) precisa ser >= número de categorias escolhidas ({len(categorias)}).")
    else:
        g = Gerador(tamanho, categorias)
        senha = g.gerar()
        print("\nSua senha gerada:")
        print(senha)