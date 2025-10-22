# Declaração
nome_completo = "Arthur Klein"

nome_completo_aspas = """Arthur
Klein"""

nome_completo_quebra = "Arthur \
Klein"

nome = "Arthur"
sobrenome = "Klein"

#Formatação
print("Nome completo (1a forma):", nome_completo)
print("Nome completo (2a forma):" + nome_completo)
print("Nome completo (3a forma):" + "Arthur" + "Klein")
print("Nome completo (4a forma):" + "Arthur", "Klein")
print("Nome completo (5a forma):", nome_completo_aspas)
print("Nome completo (6a forma):", nome_completo_quebra)
print("Nome completo (7a forma): %s" %nome_completo)
print("Nome completo (8a forma): %s %s" % (nome, sobrenome)) #mais segura em tratamento de dados
print(f"Nome completo (9a forma): {nome} {sobrenome}") #mais agradavel
print("Nome completo (9a forma): {} {}".format(nome,sobrenome))
