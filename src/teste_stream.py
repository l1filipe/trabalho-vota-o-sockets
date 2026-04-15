from models.entidades import Candidato
from network.streams import CandidatoOutputStream, CandidatoInputStream

candidatos_mock = [
    Candidato(nome="Ada Lovelace", partido="Partido da Computacao", numero=10),
    Candidato(nome="Alan Turing", partido="Partido da Logica", numero=42)
]

print("--- Iniciando Gravação ---")
with open("urna_eletronica.dat", "wb") as arquivo_destino:
    stream_out = CandidatoOutputStream(candidatos_mock, 2, 30, arquivo_destino)
    stream_out.enviar_dados()
print("Arquivo 'urna_eletronica.dat' gerado com sucesso!\n")


print("--- Iniciando Leitura  ---")
with open("urna_eletronica.dat", "rb") as arquivo_origem:
    stream_in = CandidatoInputStream(arquivo_origem)
    candidatos_lidos = stream_in.ler_dados()
    
    for cand in candidatos_lidos:
        print(f"Candidato recuperado -> Nome: {cand.nome} | Partido: {cand.partido} | Número: {cand.numero}")