# Evidências do laboratório SQL Injection

## Objetivo
Demonstrar uma falha de SQL Injection em uma aplicação local com SQLite e validar sua correção.

## Resultado observado

| Teste | Aplicação vulnerável | Aplicação corrigida |
|---|---|---|
| Login legítimo | True | True |
| Entrada manipulada | True | False |

## Análise
A aplicação vulnerável monta a consulta SQL por concatenação de strings. A entrada manipulada altera a lógica da consulta e permite contornar a autenticação.

A versão corrigida utiliza parâmetros (`?`) e envia os valores separadamente da instrução SQL. Assim, a entrada é tratada como dado, não como parte do comando.

## Correção
Utilizar consultas parametrizadas, evitar concatenação de entradas do usuário em comandos SQL e validar a autenticação com testes positivos e negativos.

## Segurança
Todos os testes foram executados localmente, em aplicação fictícia criada exclusivamente para este laboratório.
