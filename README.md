# ðŸ¤– DIO Agent

> Seu mentor com InteligÃªncia Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** Ã© um agente de IA que acompanha vocÃª na sua jornada de estudos. Ele conhece as experiÃªncias da DIO (Bootcamps, FormaÃ§Ãµes, Cursos, Desafios e muito mais) e ajuda vocÃª a estudar, praticar e planejar a sua carreira.

VocÃª nÃ£o precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor estÃ¡ pronto para usar.

---

## âœ¨ TrÃªs palavras para comeÃ§ar

- ðŸ§  **Agente de IA:** um chatbot responde perguntas. Um *agente* vai alÃ©m: lÃª, planeja e executa passos para ajudar vocÃª a alcanÃ§ar um objetivo. Ã‰ a diferenÃ§a entre alguÃ©m que explica o caminho e alguÃ©m que caminha junto com vocÃª.
- ðŸ–¥ï¸ **Harness:** Ã© o programa onde o agente roda. O agente Ã© o mentor, e o harness Ã© a sala onde vocÃªs se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vÃ¡rios harnesses.
- ðŸ§© **Skill:** Ã© uma habilidade do agente, descrita em um guia passo a passo. VocÃª nÃ£o precisa chamar a skill: o agente percebe o que vocÃª precisa e usa a certa sozinho.

Esses e outros termos estÃ£o no [GlossÃ¡rio](docs/glossary.md).

---

## ðŸš€ Comece em 3 passos

### 1ï¸âƒ£ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem estÃ¡ comeÃ§ando. Mas qualquer harness da lista funciona: escolha um e siga a instalaÃ§Ã£o da documentaÃ§Ã£o oficial dele.

| Harness | DocumentaÃ§Ã£o oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2ï¸âƒ£ Baixe o DIO Agent e abra no harness

Baixe este repositÃ³rio do jeito mais simples para vocÃª:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta pÃ¡gina, clique no botÃ£o verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lÃª esse arquivo sozinho, e o agente jÃ¡ sabe quem Ã©: o seu mentor de estudos da DIO.

### 3ï¸âƒ£ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto vocÃª dÃ¡, melhor o agente ajuda.

---

## ðŸ§© As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz vocÃª atÃ© a soluÃ§Ã£o de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "NÃ£o entendi o que Ã© uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dÃºvidas atuais (versÃµes, lanÃ§amentos, mercado) com fontes citadas | "Qual a versÃ£o estÃ¡vel do Node hoje?" |
| [RevisÃ£o de portfÃ³lio](skills/portfolio-review/SKILL.md) | DÃ¡ feedback sobre o seu portfÃ³lio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga jÃºnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda vocÃª a escolher o prÃ³ximo passo na Carreira AI Builder | "Qual FormaÃ§Ã£o AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Identifica falhas, avalia riscos e orienta correções seguras | "Analise este código em busca de vulnerabilidades." |

A pesquisa na web usa a busca do seu harness. Se ele nÃ£o tiver busca prÃ³pria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opÃ§Ã£o gratuita.

---

## ðŸ“ Modelos de prompt

Copie, preencha o que estÃ¡ entre colchetes e envie. NÃ£o precisa de formato perfeito: o agente pede mais detalhes se precisar.

**ðŸ—ºï¸ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, FormaÃ§Ã£o, AceleraÃ§Ã£o ou Carreira]
- O que jÃ¡ tenho: [um plano de aÃ§Ã£o ou de estudos, se tiver]
- Meu nÃ­vel hoje: [iniciante, intermediÃ¡rio, avanÃ§ado]
- Tempo disponÃ­vel: [ex: 1 hora por dia, de segunda a sexta]
```

**ðŸ”“ Destravar desafio**

```
Estou travado em um Desafio de [CÃ³digo, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositÃ³rio do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu cÃ³digo ou repositÃ³rio: [cole o cÃ³digo ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**ðŸ’¡ Explicar conceito**

```
Me explica o conceito de [ex: API, laÃ§o de repetiÃ§Ã£o, heranÃ§a].
- Meu nÃ­vel: [nunca vi, jÃ¡ ouvi falar, quero aprofundar]
```

**ðŸ§­ Caminho AI Builder**

```
Quero escolher meu prÃ³ximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negÃ³cio, um software, agentes que automatizam processos, ainda nÃ£o sei]
- Minha experiÃªncia com programaÃ§Ã£o: [nenhuma, o bÃ¡sico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## ðŸ”„ Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se vocÃª usou Git, rode `git pull` no terminal, dentro da pasta (ou peÃ§a para o prÃ³prio agente rodar). Se baixou o .zip, baixe de novo.

---

## ðŸ—‚ï¸ Estrutura do repositÃ³rio

```
dio-agent/
â”œâ”€â”€ README.md                Este guia
â”œâ”€â”€ AGENTS.md                DefiniÃ§Ã£o do agente (lida pelo harness)
â”œâ”€â”€ CLAUDE.md                Atalho para o Claude Code
â”œâ”€â”€ agent/
â”‚   â”œâ”€â”€ persona.md           A personalidade e o tom do agente
â”‚   â””â”€â”€ knowledge/           O que o agente sabe sobre a DIO
â”œâ”€â”€ skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
â””â”€â”€ docs/
    â”œâ”€â”€ glossary.md          GlossÃ¡rio de termos
    â””â”€â”€ youcom-mcp.md        Como conectar a busca do You.com
```

---

## ðŸ¤ Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## ðŸ’¬ Sobre este projeto

O DIO Agent foi criado para acompanhar vocÃª nos Bootcamps e FormaÃ§Ãµes da DIO. A ideia Ã© simples: aprender na era da IA fica mais fÃ¡cil quando vocÃª tem um mentor disponÃ­vel a qualquer hora.

Bons estudos, e vem com a gente. ðŸš€



## Laboratório prático: SQL Injection

O projeto inclui uma demonstração local de SQL Injection:

- `laboratorio/app.py`: aplicação intencionalmente vulnerável.
- `laboratorio/app_corrigido.py`: versão protegida com consulta parametrizada.
- `laboratorio/README.md`: objetivo, evidências, resultados e correção.

### Executar os testes

Com Python instalado, execute na raiz do repositório:

```powershell
python .\laboratorio\app.py
python .\laboratorio\app_corrigido.py

Os testes são exclusivamente locais e utilizam dados fictícios.
```
