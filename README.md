# OpenVAS • Revisão de correções e retestes

O primeiro relatório de treino tem quatro achados. No segundo, três deixaram de aparecer. Quantos têm evidência suficiente para seguir à revisão final? Apenas um.

O projeto trabalha com uma planilha didática, inspirada na leitura de relatórios do Greenbone/OpenVAS. Não houve varredura, correção ou reteste em uma VM real. O formato é próprio e não importa diretamente o relatório do produto.

![Resultado do laboratório 5 em Python](resultado.png)

## Como praticar

Baixe o projeto em **Code → Download ZIP**, extraia a pasta e abra um terminal dentro dela. Use Python 3.10 ou mais recente. No Windows, se necessário, troque `python` por `py`. No Linux ou macOS, use `python3`.

```bash
python lab.py
python testes.py
```

O primeiro comando de execução imprime a análise e atualiza [resultado.html](resultado.html). Abra o arquivo salvo no navegador, filtre a tabela e clique na pergunta para conferir a explicação. O segundo verifica a amostra original. Para começar sem instalar nada, abra diretamente o HTML baixado.

## Como revisar as evidências

1. Abra [revisao.csv](revisao.csv). Cada linha resume uma comparação. `ativo` e `item` identificam o par, `antes` e `depois` indicam presença no relatório, `escopo_igual` registra se a cobertura é comparável e `teste_funcional` registra se o serviço foi validado.
2. Em uma revisão real, mantenha uma cópia restrita dos relatórios autorizados. Compare o identificador do ativo, serviço, referência do teste, datas, cobertura e eventuais falhas de coleta. Os códigos A01 a A03 são internos ao exemplo.
3. Confira o registro da mudança. Peça a versão anterior e a efetiva, a evidência da atualização ou substituição e o responsável. Uma solicitação aberta não demonstra execução.
4. Compare as duas evidências e depois o funcionamento. Se faltar informação, registre a pendência. O programa não encerra o chamado sozinho.

| Item | O que chamou atenção | Encaminhamento |
|---|---|---|
| VM-01 / A01 | Ausente com cobertura igual e teste funcional OK | Confirmar evidência da mudança com o responsável |
| VM-01 / A02 | Componente sem suporte ainda aparece | Manter aberto e planejar substituição |
| VM-02 / A01 | Escopo diferente | Solicitar evidências comparáveis |
| VM-03 / A03 | Falta validação da aplicação | Pedir verificação funcional |

## Ficha para uma mudança autorizada

- **Antes** — ativo, componente, evidência inicial, criticidade, dono e prazo.
- **Correção prevista** — consultar orientação do fabricante, definir janela, teste em ambiente isolado e plano de reversão.
- **Depois** — registrar versão efetivamente ativa, evidência de reteste comparável e resultado do fluxo de uso.
- **Decisão** — aprovar, reabrir ou pedir mais evidência. Anotar responsável e data. O CSV ajuda nessa etapa e depende da qualidade das informações recebidas.

## Agora mude uma coisa

Na terceira linha de dados, troque `nao` por `sim` para simular a chegada de uma confirmação de cobertura. A quantidade para revisão final sobe de um para dois. Em um atendimento real o preenchimento depende de comprovação.

## O que aprendi com o exemplo

Um relatório mais curto pode esconder uma lacuna de cobertura. Antes de declarar o risco resolvido, eu verificaria a identidade da VM, a alteração aplicada e se a função usada pelas pessoas continua disponível.

### Para conferir

[Greenbone • Relatórios e gestão de vulnerabilidades](https://docs.greenbone.net/GSM-Manual/gos-24.10/en/reports.html)

[Voltar ao portfólio de Bruno Nunes](https://github.com/bruno-dsn)

