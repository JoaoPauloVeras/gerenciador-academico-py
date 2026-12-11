Sistema de Gerenciamento Acadêmico
==================================

Aplicação de linha de comando (CLI) desenvolvida em Python para cadastro de estudantes, lançamento de notas e acompanhamento de desempenho acadêmico.

O projeto aplica conceitos de Programação Orientada a Objetos (POO), separação entre regras de negócio e interface, encapsulamento, tratamento de exceções e testes automatizados.


Funcionalidades
---------------

- Cadastro de Estudantes: validação de campos obrigatórios e bloqueio de matrículas duplicadas.
- Lançamento de Notas: registro individual com validação de intervalo (0.0 a 10.0).
- Média e Situação Acadêmica: cálculo automático da média aritmética e classificação (Sem notas, Aprovado, Recuperação ou Reprovado).
- Consulta e Listagem: busca individual por matrícula e exibição formatada de todos os estudantes cadastrados.
- Tratamento de Exceções: separação clara entre erros de validação (ValueError) e de busca (LookupError).

  Tecnologias Utilizadas
----------------------

- Python 3.10+ (biblioteca padrão, sem dependências externas)
- unittest para testes automatizados
