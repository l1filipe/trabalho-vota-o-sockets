from models.entidades import Eleitor, Candidato

class VotacaoService:
    def registrar_voto(self, eleitor: Eleitor, candidato: Candidato) -> bool:
        if eleitor.votou:
            print(f"O eleitor {eleitor.titulo_eleitor} já registrou um voto!")
            return False
            
        eleitor.votou = True
        print(f"Voto registrado com sucesso para {candidato.nome}!")
        return True

class AdminService:
    def adicionar_candidato(self, candidato: Candidato) -> bool:
        print(f"Candidato {candidato.nome} cadastrado no sistema.")
        return True