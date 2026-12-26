import csv
from lab import decidir, revisar
with open('revisao.csv') as f:
    e = list(csv.DictReader(f))
assert [x[-1] for x in revisar(e)]==['Revisar para fechar','Permanece','Rever cobertura','Falta validação']
assert decidir(dict(e[0],depois=''))=='Falta validação'
assert decidir(dict(e[2],escopo_igual='sim'))=='Revisar para fechar'
print("Testes concluídos sem divergências.")
