from domain.crianca import Crianca
from domain.emprestimo import Emprestimo
from domain.brinquedo import Brinquedo
from repositories.memory import db

class LanchoneteService:
    def criar_crianca(self, crianca_id: int, nome: str = "", idade: int = "", responsavel: str = "") -> Crianca:
        #regra simples: se já existe, retorna o mesmo
        if not crianca_id.strip():
            raise ValueError("Id não pode ser vazio")

        elif crianca_id in db.criancas_por_id:
            return db.criancas_por_id[crianca_id]
        crianca = Crianca(crianca_id=crianca_id, nome=nome, idade = idade, responsavel = responsavel)
        db.criancas_por_id[crianca_id] = crianca
        return crianca

    def obter_crianca(self, crianca_id: int) -> Crianca | None:
        return db.criancas_por_id(crianca_id)

    def criar_brinquedo(self, brinquedo_id: int, nome: str = "", categoria: str = "", faixa_etaria_minima: int = "", disponivel: bool = False) -> Brinquedo:
        brinquedo = Brinquedo(brinquedo_id=brinquedo_id, nome=nome, categoria=categoria, faixa_etaria_minima=faixa_etaria_minima, disponivel=disponivel)
        db.brinquedo_por_id[brinquedo_id] = brinquedo
        return brinquedo

    def obter_brinquedo(self, brinquedo_id: int) -> Brinquedo | None:
        return db.db.brinquedo_por_id.get(brinquedo_id)

    def alterar_disponibilidade_brinquedo(self,brinquedo_id: int, nova_disponibilidade: bool) -> bool:
        brinquedo = self.obter_brinquedo(brinquedo_id)
        if not brinquedo:
            return False
        brinquedo.disponibilidade = nova_disponibilidade
        return True

    def criar_emprestimo(self, crianca_id: int, brinquedo_id: int, qtd_max_emprestimos: int) -> Emprestimo | None:
        crianca = self.obter_cliente(crianca_id)
        brinquedo = self.obter_brinquedo(brinquedo_id)
        if not crianca or not brinquedo:
            return None
        emprestimo = Emprestimo(crianca=crianca, qtd_max_emprestimos=qtd_max_emprestimos)
        if not pedido.adicionar_brinquedo(brinquedo):
            return None
        db.emprestimo_por_id[emprestimo.id] = emprestimo
        return emprestimo
    
    def alterar_emprestimo(self, id: int, brinquedo_idid: int) -> bool:
        emprestimo = db.emprestimo_por_id.get(id)
        brinquedo = self.obter_brinquedo(brinquedo_id)
        if not emprestimo or not brinquedo:
            return False
        return emprestimo.adicionar_brinquedo(brinquedo)
    
    def finalizar_emprestimo(self, id: int) -> float | None:
        emprestimo = db.emprestimos_por_id.get(id)
        if not emprestimos:
            return None
        return emprestimo.finalizar()
    
    def obter_emprestimo(self, id: int) -> Emprestimo | None:
        return db.emprestimos_por_id.get(id)

service = BrinquedotecaService()