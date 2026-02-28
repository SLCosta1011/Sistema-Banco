import accounts
from abc import ABC, abstractmethod


#Classe abstrata Person obriga a implementação por parte de suas herdeiras as propertys "name" e "age", usadas
#para uma possível alteração do 'client_1' mas principalmente para validação na classe Bank usando '.name', 
#evitando o acesso a atributos internos como _name e _age na classe Client.
class Person(ABC):

    @property
    @abstractmethod
    def name(self):
        ...
    
    @property
    @abstractmethod
    def age(self):
        ...


#Classe Client herda de Person e implementa os métodos obrigatórios. Client tem uma conta do tipo Account.
class Client(Person):

    def __init__(self, name: str, age: int):
        self.account: accounts.Account | None = None
        self._name = name
        self._age = age

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        self._name = value

    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self, value):
        self._age = value

    def __repr__(self):
        class_name = type(self).__name__
        attrs = f'{self._name!r}, {self._age!r}'
        return f'{class_name}({attrs})'
    

# Código de teste abaixo
if __name__ == '__main__':
    client_1 = Client('José', 50)
    client_1.account = accounts.CurrentAccount(10, 123)
    print(client_1)
    print(client_1.account)