materia1 = [3.4, 5.9, 7.8]
materia2 = [8.1, 6.6, 6.7]
materia3 = [4.8, 6.9, 9.6]

def media(lista):
    somatorio = 0
    for i in range(len(lista)):
        somatorio += lista[i]
    return somatorio / len(lista)

mediaMateria1 = media(materia1)
mediaMateria2 = media(materia2)
mediaMateria3 = media(materia3)

def checarMedia(media):
    if media >= 7:
        return "Aluno foi aprovado"
    else:
        return "Aluno reprovado"

print(checarMedia(mediaMateria1), mediaMateria1)
print(checarMedia(mediaMateria2), mediaMateria2)
print(checarMedia(mediaMateria3), mediaMateria3)