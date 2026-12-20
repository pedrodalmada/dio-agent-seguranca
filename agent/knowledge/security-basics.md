# Fundamentos de segurança da informação

## Vulnerabilidade, ameaça e risco

- **Vulnerabilidade:** fraqueza em um sistema, aplicação ou processo.
- **Ameaça:** situação ou agente capaz de explorar uma fraqueza.
- **Risco:** combinação da probabilidade de um evento e do impacto que ele pode causar.

## Tríade CIA

- **Confidencialidade:** somente pessoas autorizadas acessam a informação.
- **Integridade:** os dados permanecem corretos e não são alterados indevidamente.
- **Disponibilidade:** sistemas e informações permanecem acessíveis quando necessários.

## Avaliação de risco

Uma avaliação simples pode utilizar escalas de 1 a 5 para probabilidade e impacto.

Risco = Probabilidade × Impacto.

| Resultado | Severidade |
|---|---|
| 1 a 4 | Baixa |
| 5 a 9 | Média |
| 10 a 16 | Alta |
| 17 a 25 | Crítica |

A classificação é uma ferramenta de priorização, não substitui uma metodologia formal de gestão de riscos.

## SQL Injection

SQL Injection ocorre quando dados fornecidos pelo usuário são incorporados de forma insegura a uma consulta SQL.

Uma causa comum é concatenar entradas diretamente ao comando SQL.

A principal prevenção é utilizar consultas parametrizadas, que separam os dados da estrutura da instrução SQL.

Outras medidas:
- Validar entradas conforme o contexto.
- Utilizar contas de banco com privilégios mínimos.
- Não expor mensagens internas de erro.
- Manter bibliotecas e componentes atualizados.

Referências: CWE-89 e OWASP Top 10.

## MITRE ATT&CK

MITRE ATT&CK é uma base de conhecimento de táticas e técnicas observadas em comportamentos de adversários.

A técnica T1190, Exploit Public-Facing Application, pode ser relevante quando um adversário explora uma aplicação exposta publicamente. A associação depende do cenário; SQL Injection, por si só, não determina automaticamente uma técnica ATT&CK.

## Medidas defensivas

- Atualizar sistemas operacionais e dependências.
- Aplicar princípio do menor privilégio.
- Utilizar autenticação forte e MFA.
- Configurar firewall e segmentação de rede.
- Manter backups e testar restaurações.
- Monitorar logs e eventos relevantes.
- Realizar revisões de código e testes autorizados.
- Documentar evidências, riscos e correções.

## Princípio de segurança

Toda análise deve ter autorização, escopo definido e preferência por métodos não destrutivos. Nunca realizar testes contra sistemas de terceiros sem autorização explícita.
