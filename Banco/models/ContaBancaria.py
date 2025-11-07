class ContaBancaria:
    def __init__(self, titular: str, 
                       saldo: float, 
                       limite: float):
        self.__titular = titular
        self.__saldo = saldo
        self.__limite = limite
        self.__historico = []
    
    def depositar(self, valor: float):
        """ Método depositar
        Argumentos:
            valor: número float para depositar
        Retorno:
            booleano: true/false para OK/NOK
        """
        if valor > 0:
            self.__saldo += valor
            self.__historico.append([valor, self.__saldo, "depósito"])
            return True
        return False

    def sacar(self, valor):
        """ Método sacar
        Argumentos:
            valor: número float para sacar.
        Retorno:
            booleano: true/false para OK/NOK
        """
        if valor > 0:
            if self.__saldo - valor >= 0:
                self.__saldo -= valor
                self.__historico.append([valor, self.__saldo, "saque"])
                return True
            else:
                permitir = input("Deseja utilizar o limite S/N? ").upper()
                if permitir == "S":
                    if self.__saldo + self.__limite >= valor:
                        self.__saldo -= valor
                        self.__historico.append([valor, self.__saldo, "saque"])
                        return True
                    else:
                        print("Limite insuficiente!")
                else:
                    print("Optou por não usar o limite!") 
        return False
    
    def transferir(self, valor: float, destino: object):
        """ Método transferir
        Argumentos:
            valor: número float para sacar.
            destino: obj da conta de destino.
        Retorno:
            booleano: true/false para OK/NOK
        """
        if destino != None:
            if self.sacar(valor):
                if destino.depositar(valor):
                    self.__historico.append([valor, self.__saldo, "transferencia"])
                    return True
                else:
                    self.depositar(valor)
        return False
        
    def exibir_historico(self):
        print("*"*10 + "  Histórico Bancário  " + "*"*10)
        for operacao in self.__historico:
            print(f"{operacao[2]} de R$ {operacao[0]}. Saldo final de {operacao[1]}")
            
    
    def exibir_saldo(self):
        infos = f"O saldo da conta do {self.__titular}" + \
                f" é de R${self.__saldo}"
        print(infos)

















































      
    