# Laboratório – Engenharia de Software II

## Descrição do Projeto
Este projeto consiste no desenvolvimento de uma aplicação web simples para gerenciamento de tarefas (To-Do List), desenvolvida como atividade prática da disciplina Engenharia de Software II.

A aplicação permite cadastrar, listar, concluir e excluir tarefas, utilizando a linguagem Python e o framework Flask, com persistência de dados em banco SQLite.

---

## Funcionalidades
- Cadastro de tarefas
- Listagem de tarefas
- Marcação de tarefas como concluídas
- Exclusão de tarefas
- Interface web simples e acessível

---

## Qualidade de Software
O projeto aplica conceitos da norma ISO/IEC 25010, priorizando:
- Confiabilidade
- Manutenibilidade
- Usabilidade

Foram implementados testes automatizados utilizando a biblioteca pytest, garantindo o correto funcionamento das principais funcionalidades do sistema.

---

## Acessibilidade
A interface foi desenvolvida seguindo boas práticas de acessibilidade (WCAG), incluindo:
- Uso correto de rótulos em formulários
- Contraste adequado de cores
- Feedback visual claro ao usuário

---

## Segurança e Privacidade
Foram adotadas boas práticas de segurança, como o uso de ORM (SQLAlchemy) para evitar injeção de SQL.  
Em relação à privacidade, a aplicação segue os princípios da LGPD, coletando apenas informações essenciais e permitindo a exclusão dos dados cadastrados.

---

## Tecnologias Utilizadas
- Python
- Flask
- SQLite
- HTML5
- CSS3
- Pytest
- Git e GitHub

---

## Como Executar o Projeto

1. Criar e ativar o ambiente virtual:
```bash
python -m venv venv
.\venv\Scripts\activate
