# IDTRU-DL | Diagnóstico do Acre

Painel interativo comparando o desempenho do Estado do Acre com as 27 unidades da Federação nos indicadores do **IDTRU-DL** (*Índice de Desempenho das Transferências da União*).

## Estrutura do repositório

- `index.html` — Página estática autocontida (HTML/CSS/JS, dados e imagens embutidos).
- `Manual Metodológico do cálculo do IDTRU-DL.pdf` — Cópia local do manual metodológico referenciada no rodapé.
- `scripts/page_template.html`, `scripts/state_data.json`, `scripts/build_idtru_html.py` — Código-fonte e script para reconstruir `index.html` após edições.
- `Ibagens/` — Fotografias originais utilizadas no plano de fundo.

## Atualização da página

Após editar `scripts/page_template.html` ou `scripts/state_data.json`, execute na raiz do repositório:

```bash
python scripts/build_idtru_html.py
```

## Publicação na Vercel

- **Framework Preset:** `Other`
- **Root Directory:** `./`
- **Build Command:** vazio
- **Output Directory:** vazio

---

© 2026 Governo do Estado do Acre · Secretaria de Estado de Planejamento do Acre - Departamento de Estudos e Planejamento Orçamentário - DEPPO/SEPLAN  
Coordenação: Denyscley Oliveira Bandeira (Departamento de Estudos e Planejamento Orçamentário); Equipe Técnica: Ícaro Lebre Gundim (Economista), Luísa Nascimento Ribeiro (Economista), Roseneide Mendonça de Sena Caldera (Especialista Executiva – Administração), Vinicius Carneiro de Farias (Economista).
