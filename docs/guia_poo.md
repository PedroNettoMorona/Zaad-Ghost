# Guia Rápido de POO em Python (Foco em RPG)

Um resumo prático dos principais conceitos e recursos modernos de Programação Orientada a Objetos em Python para consultar durante o desenvolvimento do projeto.

---

## 1. Os 4 Pilares da POO

### Encapsulamento
Esconder detalhes internos e proteger atributos contra alterações inválidas (ex: impedir que o `hp` fique negativo ou maior que `hp_max`).
- Convenção em Python:
  - `nome`: público
  - `_hp`: protegido (aviso: "não mexa diretamente fora da classe/filhas")
  - `__segredo`: privado (Python renomeia internamente para `_Classe__segredo`)

```python
class Personagem:
    def __init__(self, nome: str, hp: int):
        self.nome = nome       # Público
        self._hp = hp          # Protegido (use @property para acessar/alterar)
        self.__critico = 0.15  # Privado
```

### Herança
Permite que uma classe filha reaproveite atributos e métodos de uma classe mãe.
```python
class Personagem:
    def __init__(self, nome: str, hp: int):
        self.nome = nome
        self.hp = hp

class Heroi(Personagem):
    def __init__(self, nome: str, hp: int, nivel: int = 1):
        super().__init__(nome, hp)  # Chama o __init__ da classe mãe
        self.nivel = nivel
```

### Polimorfismo
Classes diferentes respondem ao **mesmo método** de formas diferentes.
```python
# Tanto Guerreiro quanto Mago têm o método atacar(), mas cada um executa do seu jeito.
for combatente in [guerreiro, mago]:
    combatente.atacar(inimigo)
```

### Abstração
Definir um "contrato" (o que uma classe **deve** fazer) sem necessariamente dizer *como* ela faz.

---

## 2. Recursos Importantes em Python

### `ABC` e `@abstractmethod` (Classes Abstratas)
Impede que alguém crie um objeto direto da classe base e **obriga** as classes filhas a implementarem certos métodos.
```python
from abc import ABC, abstractmethod

class Item(ABC):
    def __init__(self, nome: str):
        self.nome = nome

    @abstractmethod
    def usar(self, alvo) -> str:
        """Toda classe filha de Item É OBRIGADA a implementar este método."""
        pass

class Pocao(Item):
    def usar(self, alvo) -> str:
        alvo.hp += 20
        return f"{alvo.nome} recuperou 20 de HP!"

# item = Item("Genérico")  -> ERRO! Não pode instanciar classe abstrata.
pocao = Pocao("Poção")     # -> OK!
```

### `@property` (Getters e Setters pythônicos)
Permite acessar um método como se fosse um atributo, útil para validar valores ou calcular algo na hora.
```python
class Personagem:
    def __init__(self, hp_max: int):
        self.hp_max = hp_max
        self._hp = hp_max

    @property
    def hp(self) -> int:
        return self._hp

    @hp.setter
    def hp(self, valor: int) -> None:
        # Garante que o HP nunca fique menor que 0 nem maior que hp_max
        self._hp = max(0, min(valor, self.hp_max))

    @property
    def esta_vivo(self) -> bool:
        return self._hp > 0

# Uso:
heroi = Personagem(100)
heroi.hp -= 150       # Chama o @hp.setter -> fica 0 (não -50)
print(heroi.esta_vivo)  # False (sem parênteses!)
```

### `@dataclass` (Classes de Dados)
Gera automaticamente `__init__`, `__repr__` (para `print`) e `__eq__` (para `==`), economizando muito código repetitivo.
```python
from dataclasses import dataclass

@dataclass
class Habilidade:
    nome: str
    custo_mp: int
    dano: int
```

### `__slots__` (Desempenho e Memória)
Por padrão, cada objeto Python guarda seus atributos em um dicionário (`__dict__`). Definir `__slots__` elimina esse dicionário, economizando memória RAM e acelerando o acesso aos atributos.
```python
class Inimigo:
    __slots__ = ("nome", "hp", "ataque")

    def __init__(self, nome: str, hp: int, ataque: int):
        self.nome = nome
        self.hp = hp
        self.ataque = ataque
```
> **Atenção:** com `__slots__`, você não pode criar atributos novos fora da lista em tempo de execução.

### `Enum` (Valores Fixos)
Evita erros de digitação com strings soltas (ex: `"fogo"` vs `"Fogo"`).
```python
from enum import Enum, auto

class TipoDano(Enum):
    FISICO = auto()
    FOGO = auto()
    GELO = auto()
```

### Métodos Especiais (Dunder Methods)
Métodos com dois underlines (`__nome__`) que integram sua classe com recursos nativos do Python:
- `__init__`: construtor (roda ao criar o objeto).
- `__str__`: define o que aparece no `print(objeto)` (amigável para o usuário).
- `__repr__`: representação técnica do objeto (útil para debug).
- `__len__`: permite usar `len(inventario)`.

```python
class Inventario:
    def __init__(self):
        self.itens = ["Poção", "Espada"]

    def __len__(self) -> int:
        return len(self.itens)

    def __str__(self) -> str:
        return f"Inventário com {len(self)} itens: {', '.join(self.itens)}"

inv = Inventario()
print(len(inv))  # 2
print(inv)       # Inventário com 2 itens: Poção, Espada
```

### `@classmethod` e `@staticmethod`
- `@classmethod`: recebe a classe (`cls`) em vez da instância (`self`). Muito usado como **fábrica alternativa** (ex: criar um inimigo a partir de um dicionário/JSON).
- `@staticmethod`: função utilitária dentro da classe que não precisa de `self` nem `cls`.

```python
import random

class Inimigo:
    def __init__(self, nome: str, hp: int):
        self.nome = nome
        self.hp = hp

    @classmethod
    def from_dict(cls, dados: dict) -> "Inimigo":
        return cls(nome=dados["nome"], hp=dados["hp"])

    @staticmethod
    def rolar_dado(lados: int = 20) -> int:
        return random.randint(1, lados)

goblin = Inimigo.from_dict({"nome": "Goblin", "hp": 30})
dano = Inimigo.rolar_dado(6)
```
