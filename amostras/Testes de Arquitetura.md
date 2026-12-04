---
tags: [conceito, testes]
aulas: [12]
---
# Testes de Arquitetura

**ArchUnit (Java), a partir de 2017**; equivalentes: import-linter (Python), dependency-cruiser (JS/TS).

**Problema:** a [[Regra da Dependência]] só em documento é violada aos poucos (um import aqui, um atalho ali). **Ideia:** escrever a regra estrutural **como teste**; a violação quebra o build no dia em que acontece.

```java
@ArchTest
static final ArchRule nucleoIsolado =
    noClasses().that().resideInAPackage("..nucleo..")
        .should().dependOnClassesThat()
        .resideInAPackage("..adaptadores..");
```
Detectaria no build o caso de "calcular tarifa" chamando a biblioteca do Pix diretamente. A generalização disso são as **fitness functions** (FORD, PARSONS, KUA, *Building Evolutionary Architectures*): qualquer característica da arquitetura escrita como verificação automática.

> [!warning] Erro frequente
> Testar o que não importa (nomes de classes) e esquecer as dependências que protegem o núcleo. Ou abrir exceção "só desta vez": cada exceção é dependência aceita sem decidir.

> [!tip] Sem ferramenta extra (prática: jogo)
> Quando a plataforma permite declarar as dependências de cada módulo (`.asmdef` no Unity, projetos `.csproj`, módulos Java/Gradle), a **própria compilação** barra a violação: no jogo, o núcleo com "sem referência à engine" não compila se alguém usar a Unity lá dentro. ArchUnit e parecidos ficam para regras que o compilador não enxerga.

## Usado em
- **jogo** · `CONSTITUTION` · uso adaptado: o `.asmdef` do Core sem referência à engine faz a própria compilação barrar a violação, sem ArchUnit

## Relacionado
[[Regra da Dependência]] · [[Arquitetura Hexagonal]]
