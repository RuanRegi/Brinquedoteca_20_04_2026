from typing import List
from domain.crianca import Crianca
from domain.brinquedo import Brinquedo

class Emprestimo:
    _seq = 1 # autoincremento (estático)
    def __init__(self, crianca: Crianca, brinquedo: Brinquedo ,qtd_max_emprestimos: int):
        self._id = Brinquedo._seq
        Brinquedo._seq += 1
        self.crianca = crianca
        self.qtd_max_emprestimos = int(qtd_max_emprestimos)
        self.listaBrinquedos: List[Brinquedo] = []
        self.status: bool = False

        if self.qtd_max_emprestimos <= 0:
            raise ValueError("Quantidade máxima deve ser maior que zero")
        elif self.brinquedo.disponibilidade == False:
            raise ValueError("Brinquedo não disponível")
        elif self.qtd_max_emprestimos > 2:
            raise ValueError("Quantidade acima de 2.")
        elif self.crianca.idade != self.brinquedo.faixa_etaria_minima:
            raise ValueError("A criança tem que possuir a mesma idade do brinquedo selecionado.")

    @property
    def id(self) -> int:
        return self._id # imutável
 
    def adicionar_brinquedo(self, brinquedo: Brinquedo) -> bool:
        if len(self.listaBrinquedos) >= self.qtd_max_emprestimos:
            return False
        self.listaBrinquedos.append(brinquedo)
        return True
 
    def finalizar(self) -> float:
        self.esta_entregue = True
        total = 0.0
        for datas in self.listaBrinquedos:
            total += datas * multa()
            if datas == 3:
                return "Criança Bloqueada."
        return float(total)
    
    def total_se_finalizado(self) -> float:
        if not self.esta_entregue:
            return 0.0
        total = 0.0
        for datas in self.listaBrinquedos:
            total += datas * multa()
            if datas == 3:
                return "Criança Bloqueada."
        return float(total)
