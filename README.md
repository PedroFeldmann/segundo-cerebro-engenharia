<div align="center">

# 🧠 Segundo Cérebro de Engenharia de Software

**Um sistema de conhecimento em Obsidian que eu uso para projetar software de verdade,<br>ligado aos meus próprios projetos e conferido por script.**

![Obsidian](https://img.shields.io/badge/Obsidian-7C3AED?style=for-the-badge&logo=obsidian&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Markdown](https://img.shields.io/badge/Markdown-000000?style=for-the-badge&logo=markdown&logoColor=white)
![Status](https://img.shields.io/badge/status-em%20uso%20diário-2ea44f?style=for-the-badge)

<img src="assets/grafo.svg" alt="Grafo do segundo cérebro: notas coloridas por tema e ligações com projetos reais" width="100%">

<sub>Grafo real do cofre, gerado por <a href="ferramentas/gerar_grafo.py"><code>gerar_grafo.py</code></a>. Cada ponto é uma nota; os pontos em azul-claro são projetos meus que aplicam os conceitos.</sub>

</div>

---

> [!NOTE]
> **Esta é a vitrine.** O cofre completo é privado. Aqui estão a ideia, a estrutura, duas notas de amostra e as ferramentas que mantêm tudo coerente.

## 💡 A ideia

Anotação de curso costuma morrer na pasta. Este cérebro foi montado para o contrário: **ser consultado ao começar um projeto** e **melhorar a cada uso real**.

- Cada conceito é uma nota curta com sempre a mesma forma: **de onde veio → o problema que resolve → a ideia → um exemplo trabalhado → o erro mais comum**.
- Quando aplico um conceito num projeto, isso fica registrado **nos dois lados** (no conceito e no projeto), dizendo com honestidade se o uso foi completo, parcial ou adaptado.
- Quando a prática contradiz a teoria, a nota ganha uma ressalva marcada como **"(prática: projeto)"**. A teoria é corrigida pelo uso.
- Um script confere tudo isso. Se algum lado esquecer o link, ele aponta o erro.

## 📊 Em números

| | |
|---|---|
| 🗒️ Notas de conceito | **~110**, em 8 temas |
| 🔗 Ligações internas | **560+** |
| 🛠️ Usos registrados em projetos reais | **48**, em **37** conceitos |
| ✅ Erros do verificador | **0** |

## 🗺️ Roteiro ao começar um projeto

A nota de entrada do cofre é um roteiro de 12 perguntas. Cada passo aponta para as notas que respondem a ele.

```mermaid
flowchart LR
    A[1 · Entender o problema] --> B[2 · Fixar o vocabulário]
    B --> C[3 · Achar as fronteiras]
    C --> D[4 · Atributos de qualidade]
    D --> E[5 · Requisitos testáveis]
    E --> F[6 · Decidir e registrar]
    F --> G[7 · Organizar a estrutura]
    G --> H[8 · Desenhar só o que ajuda]
    H --> I[9 · Integrar e aguentar falhas]
    I --> J[10 · Dados e classes]
    J --> K[11 · Proteger]
    K --> L[12 · Verificar]
    L -. fechar o ciclo .-> A
```

| Tema | Alguns conceitos |
|---|---|
| **Fundamentos** | abstração, coesão, acoplamento, invariante, reversibilidade, decisão em três partes |
| **Documentos e SDD** | PRD, Design Doc/RFC, ADR, Constitution, Spec-Driven Development, spec drift |
| **Domínio e requisitos** | DDD, linguagem ubíqua, contexto delimitado, Event Storming, EARS, cenário de qualidade |
| **Modelagem visual** | UML, C4 Model, diagrama de sequência e de estados, modelo como código (PlantUML, Mermaid, Structurizr) |
| **Arquitetura** | hexagonal, arquitetura limpa, monólito modular, microsserviços, EDA, saga, CQRS, circuit breaker, idempotência |
| **Dados e classes** | três modelos, relacional × NoSQL, modelo anêmico, cartões CRC, padrões GoF |
| **Segurança e testes** | threat modeling, STRIDE, privacy by design, LGPD, zero trust, pirâmide de testes, testes de arquitetura, TDD, teste de mutação |
| **Exemplo completo** | um sistema de estacionamento modelado de ponta a ponta: domínio, qualidade, C4 e ADRs |

## 🔁 A camada "Usado em"

```mermaid
flowchart LR
    subgraph Cérebro
      N["Nota de conceito<br/>## Usado em"]
    end
    subgraph Projeto
      P["Documento do projeto<br/>Conceitos de engenharia:"]
    end
    N -- "ida" --> P
    P -- "volta" --> N
    V{{checar_usos.py}} -. confere .-> N
    V -. confere .-> P
    P -- "a prática mostrou algo novo" --> R["Ressalva (prática: projeto)<br/>+ checklist de armadilhas"]
    R --> N
```

Hoje dois projetos meus estão ligados:

- 🎮 **Jogo em Unity 6** (privado): núcleo das regras isolado da engine em arquitetura hexagonal, com specs em EARS, ADRs e cenários de qualidade medidos.
- 🎬 **Pipeline automatizado de um canal de vídeos** (privado): constituição do projeto, ADRs, spec com critérios de aceite e diagrama C4 do pipeline.

Um exemplo do que a prática ensinou: no jogo, o arquivo de módulo do Unity (`.asmdef`) sem referência à engine faz **a própria compilação barrar** quem tentar usar a Unity dentro do núcleo. Isso virou uma dica na nota [Testes de Arquitetura](amostras/Testes%20de%20Arquitetura.md): quando a plataforma já declara as dependências, nem precisa de ArchUnit.

## 🔍 Amostras

| Nota | Por que olhar |
|---|---|
| [EARS](amostras/EARS.md) | o formato completo de uma nota de conceito, com dois usos reais comparados |
| [Testes de Arquitetura](amostras/Testes%20de%20Arquitetura.md) | uma ressalva que veio da prática |
| [Template - Conceito](amostras/Template%20-%20Conceito.md) | o molde de toda nota nova |

## 🛠️ Ferramentas

| Script | O que faz |
|---|---|
| [`checar_usos.py`](ferramentas/checar_usos.py) | confere a ida e a volta entre o cérebro e os projetos (cofres do Obsidian por `obsidian://`, pastas comuns por `file:///`), aponta links quebrados e reescreve a tabela de registro |
| [`gerar_grafo.py`](ferramentas/gerar_grafo.py) | desenha o grafo acima em SVG, com layout de forças em Python puro e sem dependências |

```bash
cp ferramentas/projetos.exemplo.json ferramentas/projetos.json   # ajuste os caminhos
python ferramentas/checar_usos.py --registro
# 48 usos em 37 conceitos; 0 erro(s), 0 aviso(s)
```

## 📚 Base

O ponto de partida foi a disciplina de Projeto e Modelagem de Software da graduação, ampliada com as fontes originais (Evans, Brown, Cockburn, Martin, Ford/Parsons/Kua, Mavin, entre outros) e com o que aprendi aplicando nos projetos.

---

<div align="center">
<sub>As ferramentas em <code>ferramentas/</code> estão sob licença MIT. As notas de amostra são mostradas para leitura (todos os direitos reservados).</sub>
</div>
