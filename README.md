# Kevin Figueiredo

Sou estagiário de engenharia SMD em Manaus e desenvolvo ferramentas em Rust para o chão de fábrica. No NOVA, exploro arquitetura de computadores e aprendizado de máquina. Também desenvolvo aplicações web e já trabalhei com medição de tensão em placas usando Arduino.

<p>
  <img alt="Rust" src="https://img.shields.io/badge/Rust-24292F?style=for-the-badge&amp;logo=rust&amp;logoColor=white" />
  <img alt="Dart" src="https://img.shields.io/badge/Dart-075985?style=for-the-badge&amp;logo=dart&amp;logoColor=white" />
  <img alt="Delphi" src="https://img.shields.io/badge/Delphi-A61D35?style=for-the-badge&amp;logo=delphi&amp;logoColor=white" />
</p>

## Projetos em destaque

### [Underfill / ADES](https://github.com/vinKe005/ADES-releases) · Rust

No chão de fábrica, o técnico usa o ADES para preparar a aplicação de underfill em uma placa. Ele abre o arquivo Gerber (RS-274X), marca os fiduciais e os pontos de aplicação e exporta o job para a máquina de jetting.

### [NOVA](https://github.com/vinKe005/NOVA) · Rust e microcódigo

O NOVA é um chip virtual para executar, treinar e comprimir redes neurais em microcódigo. No [experimento com XOR](https://github.com/vinKe005/NOVA#exemplos), reduzir a precisão de F32 para INT4 levou os pesos de 96 para 20 bytes, com erro quadrático médio de aproximadamente 0,002. Com pesos ternários, o tamanho caiu para 14 bytes e o erro subiu para 0,069.

<p align="center">
  <a href="https://linkedin.com/in/kevin-mikael-ribeiro-de-figueiredo-6a90a3263"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" /></a>
  <a href="mailto:kevin.mikaelbht@gmail.com"><img alt="E-mail" src="https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white" /></a>
</p>

### Aplicações, ferramentas e eletrônica

| Projeto | Descrição | Stack |
|---|---|---|
| **[Medidor de tensão](https://github.com/vinKe005/medidor-tensao-arduino)** | Projeto de conclusão do curso técnico. Monitora a tensão de placas em teste, exibe a leitura em LCD e emite alerta sonoro acima de 1 V. | Arduino UNO |
| **[Economist](https://github.com/vinKe005/Economist)** | App instalável no iPhone para finanças pessoais, com análise de orçamento e projeção de patrimônio. Os dados ficam no aparelho. | Web · PWA |
| **[Cards](https://github.com/vinKe005/Cards)** | Sorteador de cartas de desafios para grupos, com tema do Egito antigo. | Web |
| <img src="assets/icons/codegraph.svg" width="28" align="center" /> **[CodeGraph](https://github.com/vinKe005/codegraph-me-)** | Fork com alterações próprias de uma ferramenta que mapeia código em grafo | TypeScript · Svelte |
| <img src="assets/icons/clock-crash.svg" width="28" align="center" /> **Clock-crash** | CLI que trava os clocks da GPU NVIDIA para evitar micro-stuttering, monitorando temperatura via NVML e CUDA Driver API | Rust |
| <img src="assets/icons/photocraft.png" width="28" align="center" /> **[PhotoCraft Mobile](https://github.com/vinKe005/photocraft-web-mobile)** | Versão web mobile do PhotoCraft | Web |
| <img src="assets/icons/symbiosis.png" width="28" align="center" /> **Symbiosis** | Otimizador de Windows para notebook gamer | Rust |
| <img src="assets/icons/glasser.svg" width="28" align="center" /> **Pirâmide de Glasser** | Trilha de estudo com dois agentes de IA (Curador e Mentor) baseada na pirâmide de aprendizagem | JavaScript · IA |

---

## Sobre mim

```rust
struct Kevin {
    local:      &'static str,
    atuacao:    &'static str,
    formacao:   &'static str,
    foco:       [&'static str; 4],
    meta_2036:  &'static str,
}

const ME: Kevin = Kevin {
    local:     "Manaus, AM — Brasil",
    atuacao:   "Estagiário de Engenharia SMD (manufatura eletrônica)",
    formacao:  "Graduação em Engenharia de Software",
    foco:      ["Rust", "Sistemas de baixo nível", "Computação gráfica", "IA"],
    meta_2036: "Empresa própria de software + pesquisa em IA e hardware",
};
```

- Crio ferramentas reais para o chão de fábrica: conversores de receitas, estações CAM e verificação de fixtures
- Rust é minha linguagem principal — do desktop ao baixo nível
- Estudando como levar uma IA autoral até o nível de microcódigo

---

## Outras ferramentas e tecnologias

<p align="center">
  <img src="https://skillicons.dev/icons?i=js,ts,html,css,arduino,git,github,windows,vscode&perline=10" />
</p>

---

## Desenvolvimento com IA

Uso IA como parceira de engenharia no dia a dia — todos os meus projetos foram construídos em par com o **Claude**.
Eu defino a arquitetura, o problema e os critérios; a IA acelera pesquisa, implementação, revisão e documentação.

<p align="center">
  <img src="https://img.shields.io/badge/Claude-D97757?style=for-the-badge&logo=claude&logoColor=white" />
  <img src="https://img.shields.io/badge/Claude_Code-191919?style=for-the-badge&logo=anthropic&logoColor=white" />
  <img src="https://img.shields.io/badge/MCP-000000?style=for-the-badge&logo=modelcontextprotocol&logoColor=white" />
  <img src="https://img.shields.io/badge/Gemini_API-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" />
  <img src="https://img.shields.io/badge/Groq-F55036?style=for-the-badge&logoColor=white" />
  <img src="https://img.shields.io/badge/Ollama-000000?style=for-the-badge&logo=ollama&logoColor=white" />
</p>

- **Engenharia de prompt e contexto** — especificar problemas, restrições e critérios de aceite para gerar código confiável
- **Desenvolvimento agêntico** — Claude Code com repositórios, skills e servidores MCP
- **Revisão crítica** — validar, testar e corrigir o que a IA produz antes de ir para produção
- **Apps com LLM** — sistemas multiagente (ex.: Pirâmide de Glasser, com Curador e Mentor sobre Gemini, Groq ou Ollama)

---

## Estatísticas

<p align="center">
  <img src="./assets/skills-radar.svg" width="80%" />
</p>

<p align="center">
  <img src="./profile-summary-card-output/github_dark/0-profile-details.svg" width="100%" />
</p>

<p align="center">
  <img src="./profile-summary-card-output/github_dark/1-repos-per-language.svg" width="32%" />
  <img src="./profile-summary-card-output/github_dark/2-most-commit-language.svg" width="32%" />
  <img src="./profile-summary-card-output/github_dark/3-stats.svg" width="32%" />
</p>

---

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:00ff9c,50:203a43,100:0f2027&height=110&section=footer" />
</p>
