# 🔐 Gerador de Senhas Seguras

Gerador de senhas em Python, construído com foco em **aleatoriedade criptograficamente segura** e boas práticas de **Programação Orientada a Objetos (POO)**.

## 📋 Sobre o projeto

Diferente de geradores de senha "ingênuos" que usam `random` (inseguro para fins criptográficos), este projeto utiliza o módulo `secrets` do Python, projetado especificamente para geração de tokens, senhas e valores sensíveis.

O projeto foi desenvolvido como exercício prático de:
- Fundamentos de segurança aplicada (AppSec)
- POO em Python com encapsulamento (métodos privados)
- Boas práticas de geração aleatória segura

## ⚙️ Funcionalidades

- Geração de senha com **tamanho customizável**
- Escolha de categorias de caracteres:
  - Letras minúsculas
  - Letras maiúsculas
  - Números
  - Símbolos
- Garante que **todas as categorias escolhidas** apareçam na senha final
- Validação básica de entrada (tamanho mínimo, categorias obrigatórias)

## 🧠 Conceitos de segurança aplicados

| Conceito | Por que importa |
|---|---|
| `secrets.choice()` / `secrets.randbelow()` | Aleatoriedade não previsível, adequada para uso criptográfico (diferente de `random`, que é determinístico) |
| Garantia de categorias mínimas | Evita que o sorteio aleatório "esqueça" uma categoria por acaso, reduzindo a entropia da senha |
| Fisher-Yates Shuffle (implementado manualmente) | Embaralha os caracteres de forma justa e segura, evitando padrões previsíveis na posição dos caracteres |

## 🗂️ Estrutura do projeto

```
gerador_de_senhas/
├── gerador.py   # Classe Gerador (lógica de geração de senha)
├── main.py      # Interação com o usuário via terminal
└── README.md
```

## ▶️ Como executar

```bash
python3 main.py
```

O programa vai perguntar:
- O tamanho desejado da senha
- Quais categorias de caracteres incluir (s/n para cada uma)

Exemplo de execução:
```
Digite o tamanho da senha: 12
Incluir letras minúsculas? (s/n): s
Incluir letras maiúsculas? (s/n): s
Incluir números? (s/n): s
Incluir símbolos? (s/n): s

Sua senha gerada:
E]Bz8zSL3:o[
```

## 🧩 Como usar a classe em outro projeto

```python
from gerador import Gerador
import string

g = Gerador(tamanho=16, categorias=[string.ascii_lowercase, string.digits, string.punctuation])
senha = g.gerar()
print(senha)
```

## 🚀 Possíveis evoluções futuras

- [ ] Validação de entrada mais robusta (tratar valores não numéricos sem quebrar o programa)
- [ ] Interface via linha de comando com `argparse` (ex: `python main.py --tamanho 12 --simbolos`)
- [ ] Testes unitários com `pytest`
- [ ] Verificação de força da senha gerada

## 🛠️ Tecnologias

- Python 3
- Módulos padrão: `string`, `secrets`

---

Projeto desenvolvido como exercício de estudo em Python, POO e fundamentos de AppSec.
