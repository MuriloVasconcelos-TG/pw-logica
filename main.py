alunos = {}
def cadastrar(nome, nota):
    alunos[nome] = nota

def buscar(nome):
    return alunos.get(nome)

def media_geral():
    if len(alunos) == 0:
        return None
    return sum(alunos.values()) / len(alunos)

cadastrar("Ana", 8.5)
cadastrar("João", 7.5)
cadastrar("Ricardo", 10)

print(f"Nota da Ana: {buscar('ana')}")
print(f"Nota do Ricardo {buscar('Ricardo')}")
print(f"Média geral: {media_geral():.2f}")
