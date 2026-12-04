---
tags: [conceito, requisitos]
aulas: [5]
---
# EARS

**Easy Approach to Requirements Syntax**. Alistair Mavin e colegas, **Rolls-Royce**, IEEE RE **2009**, para controle de motores aeronáuticos (requisito ambíguo gera acidente).

**Quatro doenças do texto livre:** ambiguidade (duas leituras), vaguidade (adjetivo no lugar de medida), omissão (não diz quando vale), complexidade (três exigências num parágrafo).

**Resposta: restringir a sintaxe sem abandonar o idioma.** Notações formais anteriores fracassaram porque o especialista não conseguia ler e corrigir. "Formulário, não idioma novo."

Estrutura: `[pré-condição] [gatilho] o SISTEMA DEVE <resposta>`

| Molde | Forma | Exemplo |
|---|---|---|
| Sempre (ubíquo) | O sistema DEVE... | registrar data e hora de toda entrada |
| Por evento | **QUANDO** <gatilho>, o sistema DEVE... | Quando a saída for solicitada, calcular o valor devido |
| Por estado | **ENQUANTO** <estado>, ... | Enquanto a rede estiver indisponível, operar com dados locais |
| Opcional | **ONDE** <recurso presente>, ... | Onde houver totem, oferecer quitação no totem |
| Indesejado | **SE** <condição>, **ENTÃO** ... | Se o veículo já tiver permanência aberta, bloquear a entrada |

O **indesejado** é o mais subutilizado e o que mais previne defeito: obriga a pensar no que **não** deve acontecer.

> [!warning] O que EARS não resolve
> Organiza a **forma**, não o conteúdo (molde certo com regra errada continua errado). E **não cobre atributos de qualidade** (use cenário). Funcional em EARS; qualidade em cenário.

## Usado em
- **canal** · `Spec-de-episodio` · só o molde ubíquo ("o episódio DEVE…"); falta usar QUANDO e SE…ENTÃO, o molde que mais previne defeito
- **jogo** · `SPEC-001-morte-e-reinicio` · usa QUANDO, ENQUANTO e SE…ENTÃO; o molde indesejado cobre trapaça, falta de vaga e falta de ponto de surgimento

## Relacionado
[[Requisito Verificável]] · [[Critério de Aceite]] · [[Cenário de Qualidade]]
