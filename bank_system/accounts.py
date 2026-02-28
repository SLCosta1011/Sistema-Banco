from abc import ABC, abstractmethod

#Classe abstrata "Account", força as classes que herdam dela a implementar seus métodos.
class Account(ABC):
    @abstractmethod
    def __init__(self):
        ...

    @abstractmethod
    def deposit_money(self, deposit):
        ...

    @abstractmethod
    def withdraw_money(self):
        ...


#A classe abaixo serve para definir os dados da conta do cliente: (número da conta e agência bancária).
# O saldo é protegido e não é acessado de fora da classe, sendo alterado somente com a chamada dos métodos
# deposit_money() e withdraw_money(). 
class CurrentAccount(Account):
    def __init__(self, account_number: int, agency: int):
        self.account_number = account_number
        self.agency = agency
        self._client_balance = 0

    def deposit_money(self, deposit_value) -> float:
        if deposit_value > 0:
            print(f'Seu saldo é R${self._client_balance:.2f}')
            print(f'Depositando R${deposit_value:.2f}')
            self._client_balance += deposit_value
            print(f'Agora seu saldo é R${self._client_balance:.2f}')
            print()
            return self._client_balance
        print(f'O depósito deve ser maior que R${deposit_value:.2f}.')
        return self._client_balance
    
    def withdraw_money(self, withdraw_value: float) -> float:
        if self._client_balance > 0 and withdraw_value <= self._client_balance:
            print(f'Seu saldo é R${self._client_balance:.2f}')
            print(f'Sacando R${withdraw_value:.2f}')
            self._client_balance -= withdraw_value
            print(f'Agora seu saldo é R${self._client_balance:.2f}')
            print()
            return self._client_balance
        print(f'Não foi possível sacar R${withdraw_value:.2f} pois seu saldo é R${self._client_balance:.2f}.')
        return self._client_balance
    
    def __repr__(self):
        class_name = type(self).__name__
        attrs = f'{self.account_number}, {self.agency}'
        return f'{class_name}({attrs})'
