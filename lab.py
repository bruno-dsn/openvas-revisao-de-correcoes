"""Compara evidências declaradas numa planilha de revisão, sem acessar a VM."""
import csv
from painel import mostrar

def decidir(r):
    if r['antes'] != 'presente' or r['escopo_igual'] != 'sim':
        return 'Rever cobertura'
    if r['depois'] == 'presente':
        return 'Permanece'
    if r['depois'] != 'ausente' or r['teste_funcional'] != 'ok':
        return 'Falta validação'
    return 'Revisar para fechar'

def revisar(registros):
    return [[e['ativo'],e['item'],e['observacao'],e['depois'],decidir(e)] for e in registros]

if __name__=='__main__':
    with open('revisao.csv',encoding='utf-8-sig',newline='') as f:
        linhas = revisar(csv.DictReader(f))
    candidatos = sum(l[-1]=='Revisar para fechar' for l in linhas)
    mostrar(5,'O achado sumiu. Posso fechar o chamado?', 'RETESTE  /  CSV',
            [('Antes',len(linhas)),('Ausentes depois',sum(l[3]=='ausente' for l in linhas)),
             ('Para revisão final',candidatos)],
            ['Ativo','Item','Descrição','Reteste','Decisão'],linhas,
            'Por que a VM-02 ficou em aberto?',
            'O escopo mudou. Sem cobertura equivalente, a ausência no segundo relatório é uma lacuna de evidência.')
