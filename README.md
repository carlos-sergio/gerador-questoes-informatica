# Gerador de Questões de Informática

## Contexto
Na preparação de alunos para avaliações e concursos, eu precisava de simulados rápidos, com correção imediata e diagnóstico por tema, sem depender de plataformas pagas.

## Problema
Montar simulados manualmente consome tempo, a correção é lenta e o aluno não sabe em quais temas está errando — recebe só a nota final, sem orientação de estudo.

## Solução
Aplicação em Python que:
1. Mantém o banco de questões em **JSON**, separado do código — adicionar questão nova não exige programar;
2. Valida a estrutura do banco ao carregar, com mensagens de erro claras;
3. Sorteia questões e aplica o simulado no terminal, validando a resposta digitada;
4. Corrige na hora, com comentário explicativo em caso de erro;
5. Gera relatório de acertos **por tema**, indicando o que revisar.

## Tecnologias
- Python 3 (json, random, collections)
- Modularização em funções, tratamento de exceções e validação de entrada

## Minha participação
Concepção pedagógica, elaboração das questões com gabarito comentado, implementação completa e testes com alunos em sala.

## Resultados
- Simulado aplicado e corrigido em minutos;
- Diagnóstico por tema orientando o plano de revisão de cada aluno;
- Banco de questões reutilizável e expansível sem alterar o código.

## Como executar
```bash
python gerador.py
```
Para adicionar questões, basta incluir novos itens em `questoes.json` seguindo a mesma estrutura.
