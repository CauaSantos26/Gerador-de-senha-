import secrets
import random
import string


class Gerador:
    def __init__(self, tamanho, categorias):
        # aqui só GUARDA os dados recebidos, não faz lógica nenhuma
        self.tamanho = tamanho
        self.categorias = categorias


    def gerar(self):
        # METODO PÚBLICO - é o que quem usa a classe vai chamar
        # ele vai USAR self.tamanho e self.categorias
        # e vai CHAMAR os métodos privados abaixo, na ordem certa
        
       caracteres = self._completar_resto()
       senha_embaralhada = self._embaralhar(caracteres)
       return "".join(senha_embaralhada)

    def _garantir_minimo(self):
        # METODO PRIVADO - sorteia 1 caractere de cada categoria
        minimo = []
        for categoria in self.categorias:
            caractere = secrets.choice(categoria)
            minimo.append(caractere)
        return minimo

    def _completar_resto(self):
        # METODO PRIVADO - completa o restante dos caracteres
        minimo = self._garantir_minimo()
        quantidade_garantida = len(minimo)
        faltam = self.tamanho - quantidade_garantida
        todas_juntas = "".join(self.categorias)

        resto = []

        for _ in range(faltam):
            caractere = secrets.choice(todas_juntas)
            resto.append(caractere)

        return  minimo + resto

    #METODO PRIVADO - é o Fisher-Yates que você já validou
    def _embaralhar(self, lista):
        for i in range(len(lista) - 1, 0, -1):
            j = secrets.randbelow(i + 1)
            lista[i], lista[j] = lista[j], lista[i]

        return lista
