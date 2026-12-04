<!-- Banner animado -->
<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f2027,50:203a43,100:00ff9c&height=200&section=header&text=Kevin%20Figueiredo&fontSize=48&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=Rust%20%E2%80%A2%20Sistemas%20%E2%80%A2%20Engenharia%20SMD%20%E2%80%A2%20IA&descAlignY=58&descSize=18" />
</p>

<p align="center">
  <a href="https://git.io/typing-svg">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&pause=1000&color=00FF9C&center=true&vCenter=true&width=600&lines=Desenvolvedor+Rust+%F0%9F%A6%80;Engenharia+SMD+na+ind%C3%BAstria+%E2%9A%99%EF%B8%8F;Pesquisa+em+IA+e+hardware+%F0%9F%A7%A0" alt="Typing SVG" />
  </a>
</p>

<p align="center">
  <a href="https://linkedin.com/in/kevin-mikael-ribeiro-de-figueiredo-6a90a3263"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" /></a>
  <a href="mailto:kevin.mikaelbht@gmail.com"><img src="https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white" /></a>
  <img src="https://komarev.com/ghpvc/?username=vinKe005&style=for-the-badge&color=00ff9c&label=VISITAS" />
</p>

---

## 🚀 Projetos em destaque

### [Underfill / ADES](https://github.com/vinKe005/ADES-releases) · Rust

No chão de fábrica, o técnico usa o ADES para preparar a aplicação de underfill em uma placa. Ele abre o arquivo Gerber (RS-274X), marca os fiduciais e os pontos de aplicação e exporta o job para a máquina de jetting.

### [NOVA](https://github.com/vinKe005/NOVA) · Rust e microcódigo

O NOVA é um chip virtual para executar, treinar e comprimir redes neurais em microcódigo. No [experimento com XOR](https://github.com/vinKe005/NOVA#exemplos), reduzir a precisão de F32 para INT4 levou os pesos de 96 para 20 bytes, com erro quadrático médio de aproximadamente 0,002. Com pesos ternários, o tamanho caiu para 14 bytes e o erro subiu para 0,069.

### Outros projetos

| Projeto | Descrição | Stack |
|---|---|---|
| <img src="assets/icons/codegraph.svg" width="28" align="center" /> **[CodeGraph](https://github.com/vinKe005/codegraph-me-)** | Fork com alterações próprias de uma ferramenta que mapeia código em grafo | TypeScript · Svelte |
| <img src="assets/icons/clock-crash.svg" width="28" align="center" /> **Clock-crash** | CLI que trava os clocks da GPU NVIDIA para evitar micro-stuttering, monitorando temperatura via NVML e CUDA Driver API | Rust |
| <img src="assets/icons/photocraft.png" width="28" align="center" /> **[PhotoCraft Mobile](https://github.com/vinKe005/photocraft-web-mobile)** | Versão web mobile do PhotoCraft | Web |
| <img src="assets/icons/symbiosis.png" width="28" align="center" /> **Symbiosis** | Otimizador de Windows para notebook gamer | Rust |
| <img src="assets/icons/glasser.svg" width="28" align="center" /> **Pirâmide de Glasser** | Trilha de estudo com dois agentes de IA (Curador e Mentor) baseada na pirâmide de aprendizagem | JavaScript · IA |

---

## 👨‍💻 Sobre mim

```rust
struct Kevin {
    local:      &'static str,
    atuacao:    &'static str,
    formacao:   &'static str,
    foco:       [&'static str; 4],
    meta_2036:  &'static str,
}

const ME: Kevin = Kevin {
    local:     "Manaus, AM — Brasil 🌳",
    atuacao:   "Estagiário de Engenharia SMD (manufatura eletrônica)",
    formacao:  "Graduação em Engenharia de Software",
    foco:      ["Rust", "Sistemas de baixo nível", "Computação gráfica", "IA"],
    meta_2036: "Empresa própria de software + pesquisa em IA e hardware",
};
```

- 🏭 Crio ferramentas reais para o chão de fábrica: conversores de receitas, estações CAM e verificação de fixtures
- 🦀 Rust é minha linguagem principal — do desktop ao baixo nível
- 🧠 Estudando como levar uma IA autoral até o nível de microcódigo

---

## 🛠️ Stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=rust,js,ts,html,css,arduino,git,github,windows,vscode&perline=10" />
</p>

---

## 🤖 Desenvolvimento com IA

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

- 🧭 **Engenharia de prompt e contexto** — especificar problemas, restrições e critérios de aceite para gerar código confiável
- 🛠️ **Desenvolvimento agêntico** — Claude Code com repositórios, skills e servidores MCP
- 🔍 **Revisão crítica** — validar, testar e corrigir o que a IA produz antes de ir para produção
- 🧩 **Apps com LLM** — sistemas multiagente (ex.: Pirâmide de Glasser, com Curador e Mentor sobre Gemini, Groq ou Ollama)

---

## 📊 Estatísticas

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

<p align="center">
  <img src="https://streak-stats.demolab.com/?user=vinKe005&theme=dark&hide_border=true&background=0d1117&ring=00ff9c&fire=00ff9c&currStreakLabel=00ff9c" />
</p>

---

## 🏆 Troféus

<p align="center">
  <img src="./assets/trophies.svg" width="100%" />
</p>

---

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:00ff9c,50:203a43,100:0f2027&height=110&section=footer" />
</p>
