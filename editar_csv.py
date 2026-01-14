import csv

#with evita erro
with open(r"C:\Users\922027\Documents\Babis\catalogos_git\catalogo_xml_3\teste4.csv", "r", encoding="utf-8") as csv_file:
    leitor = csv.reader(csv_file, delimiter=";")
    next(leitor)

    contador = 1

    for nome, sobrenome, idade in leitor:
        conteudo = f'NOME = "{nome}", SOBRENOME = "{sobrenome}", IDADE = {idade}'

        caminho_saida = fr"C:\Users\922027\Documents\Babis\catalogos_git\catalogo_xml_3\text_{contador}.txt"

        with open(caminho_saida, "w", encoding="utf-8") as txt:
            txt.write(conteudo)

        contador += 1