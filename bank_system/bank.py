import person
import accounts


#A classe Bank serve para receber e autenticar os clientes que solicitam acesso ao serviço.
#Somente com a validação feita no método "authenticate()" é possível depositar ou sacar dinheiro da conta.
class Bank:
    def __init__(self, 
                 bank_clients: list[person.Person] | None=None, account_number_bank: list[accounts.Account] | None=None,
                   bank_agency: list[int] | None=None):
        self.bank_clients = bank_clients or []
        self.account_number_bank = account_number_bank or []
        self.bank_agency = bank_agency or []
    
    def client_check(self, value):
        return any(
            registered_name.name == value.name
            for registered_name in self.bank_clients
        )

    def account_number_check(self, value):
        if value in self.account_number_bank:
            return True
        return False
        
    def agency_check(self, value):
        if value in self.bank_agency:
            return True
        return False
    
    def authenticate(self, client: person.Person, account: accounts.Account):
        return (self.client_check(client) and self.account_number_check(account.account_number) and \
            self.agency_check(account.agency))

# Código de teste, abaixo um exemplo usando "client_1"
if __name__ == '__main__':
    client_1 = person.Client('José', 50)
    client_1_account = accounts.CurrentAccount(1234, 10)
    client_1.account = client_1_account
    print(client_1)
    print(client_1_account)
    print()

    bank = Bank()
    bank.bank_clients.extend([client_1])
    bank.account_number_bank.append(client_1_account.account_number)
    bank.bank_agency.append(client_1_account.agency)

    if bank.authenticate(client_1, client_1_account):
        client_1_account.deposit_money(100)
        client_1_account.withdraw_money(50)
        client_1_account.withdraw_money(60)
    else:
        print('Esta conta não pertence a este banco.')
