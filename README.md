ANÁLISE DE RESENHAS COM MODELO DE LINGUAGEM LOCAL
==================================================

Este projeto processa resenhas de usuários a partir de um arquivo de texto,
utilizando um modelo de linguagem executado localmente para extrair
informações estruturadas e gerar estatísticas de sentimento.


FLUXO DE EXECUÇÃO
-----------------

O código é dividido em quatro etapas:

1. CARREGAMENTO DOS DADOS
   O código lê um arquivo .txt em que cada linha corresponde a uma resenha
   e armazena o conteúdo em uma lista Python, com uma resenha por elemento.

2. EXTRAÇÃO COM O MODELO LOCAL
   A lista de resenhas é enviada ao modelo de linguagem que está rodando
   localmente. O modelo analisa cada resenha e devolve o resultado em
   formato JSON, onde cada item contém os campos:

     - usuario ............ identificação do autor da resenha
     - resenha_original ... texto da resenha no idioma de origem
     - resenha_pt ......... tradução da resenha para o português
     - avaliacao .......... classificação de sentimento: Positiva,
                            Negativa ou Neutra

3. CONVERSÃO DA RESPOSTA
   O JSON retornado pelo modelo é convertido em uma lista de dicionários
   Python, facilitando o acesso e a manipulação dos dados nas etapas
   seguintes.

4. PROCESSAMENTO E CONSOLIDAÇÃO
   Uma função recebe a lista de dicionários e a percorre, realizando duas
   operações:

     a) Contabiliza a quantidade de avaliações positivas, negativas e
        neutras.

     b) Une os itens da lista em uma única variável do tipo string,
        utilizando um separador.

   Ao final, a função retorna tanto as contagens quanto a string
   consolidada.


RESULTADO
---------

Um pipeline simples para transformar resenhas em texto bruto em dados
estruturados, traduzidos e classificados por sentimento, sem depender de
serviços externos, já que todo o processamento de linguagem é feito por um
modelo local.