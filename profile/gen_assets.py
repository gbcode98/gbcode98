"""Gera os SVGs estáticos do perfil (banner, títulos, cards).

Uso: python profile/gen_assets.py   (gera tudo dentro de profile/)
"""
from pathlib import Path

from theme import (BG, BORDER, CYAN, GOLD, GREEN, MONO, MUTED, ORANGE, PANEL, PANEL2, PINK, SANS,
                   SILVER, TEXT, VIOLET, VIOLET2, chip, chips, corners, esc, svg, text)

OUT = Path(__file__).parent
PROMPT = "gabriel@github"


def save(name, content):
    (OUT / name).write_text(content, encoding="utf-8")


# ----------------------------------------------------------------- header
def header():
    W, H = 1200, 360
    phrases = [
        "orquestrando pipelines de ETL com Airflow",
        "modelando data warehouses no PostgreSQL",
        "montando um data lake 100% open source",
        "transformando dados em dashboards",
    ]
    # cada frase: digita (1.2s), fica, apaga — ciclo total
    slot, total = 3.5, 3.5 * len(phrases)
    typer = []
    for i, p in enumerate(phrases):
        a = i * slot / total
        b = (i * slot + 1.3) / total
        c = (i * slot + slot - 0.35) / total
        d = (i * slot + slot) / total
        wfull = len(p) * 11.3 + 4
        kt = sorted({0.0, a, b, c, d, 1.0})
        vals = []
        for k in kt:
            if k < a or k >= d:
                vals.append(0)
            elif k < b:
                vals.append(0 if k == a else wfull)
            elif k <= c:
                vals.append(wfull)
            else:
                vals.append(0)
        typer.append(
            f'<clipPath id="ty{i}"><rect x="96" y="226" height="34" width="0">'
            f'<animate attributeName="width" dur="{total}s" repeatCount="indefinite" calcMode="linear" '
            f'keyTimes="{";".join(f"{k:.4f}" for k in kt)}" values="{";".join(str(round(v, 1)) for v in vals)}"/>'
            f"</rect></clipPath>"
        )
    typer_txt = "".join(
        f'<g clip-path="url(#ty{i})">'
        + text(96, 250, p, 19, TEXT, MONO)
        + "</g>"
        for i, p in enumerate(phrases)
    )

    # dicionário em Python: (chave, valor)
    code = [
        ("cargo", '"Engenheiro de Dados Sênior"'),
        ("empresa", '"Radar Saúde"'),
        ("local", '"Florianópolis, SC"'),
        ("experiencia", '"5+ anos em dados de saúde"'),
        ("pipelines", '"4.000+ · 400+ municípios"'),
    ]
    rows = [None] + code + [None]
    lines = []
    for i, row in enumerate(rows):
        y = 128 + i * 25
        delay = 0.6 + i * 0.22
        if i == 0:
            spans = (f'<tspan fill="{TEXT}">gabriel</tspan><tspan fill="{MUTED}">: </tspan>'
                     f'<tspan fill="{PINK}">dict</tspan><tspan fill="{MUTED}"> = {{</tspan>')
        elif row is None:
            spans = f'<tspan fill="{MUTED}">}}</tspan>'
        else:
            k, v = row
            spans = (f'<tspan fill="{MUTED}">  "</tspan><tspan fill="{CYAN}">{esc(k)}</tspan>'
                     f'<tspan fill="{MUTED}">": </tspan><tspan fill="{GREEN}">{esc(v)}</tspan>'
                     f'<tspan fill="{MUTED}">,</tspan>')
        lines.append(
            f'<text x="742" y="{y}" font-family="{MONO}" font-size="13.5" opacity="0" xml:space="preserve">{spans}'
            f'<animate attributeName="opacity" from="0" to="1" dur=".35s" begin="{delay:.2f}s" fill="freeze"/></text>'
            f'<text x="722" y="{y}" font-family="{MONO}" font-size="12" fill="#3b4058" text-anchor="end">{i+1}</text>'
        )
    last = len(rows) - 1

    body = f"""
<defs>
  <pattern id="dots" width="26" height="26" patternUnits="userSpaceOnUse">
    <circle cx="2" cy="2" r="1.1" fill="{VIOLET}" fill-opacity=".10"/>
  </pattern>
  <radialGradient id="g1" cx=".16" cy=".2" r=".55"><stop offset="0" stop-color="{VIOLET2}" stop-opacity=".30"/><stop offset="1" stop-color="{VIOLET2}" stop-opacity="0"/></radialGradient>
  <radialGradient id="g2" cx=".85" cy=".9" r=".5"><stop offset="0" stop-color="{CYAN}" stop-opacity=".16"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>
  <linearGradient id="name" x1="0" x2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".55" stop-color="{VIOLET}"/><stop offset="1" stop-color="{CYAN}"/></linearGradient>
  <clipPath id="rv"><rect x="0" y="0" width="0" height="{H}"><animate attributeName="width" from="0" to="680" dur="1.3s" begin=".15s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".2 .7 .2 1"/></rect></clipPath>
  <style>@keyframes bl{{50%{{opacity:0}}}} .cur{{animation:bl 1s steps(1) infinite}}</style>
  {''.join(typer)}
</defs>
<rect width="{W}" height="{H}" rx="14" fill="{BG}"/>
<rect width="{W}" height="{H}" rx="14" fill="url(#dots)"/>
<rect width="{W}" height="{H}" rx="14" fill="url(#g1)"/>
<rect width="{W}" height="{H}" rx="14" fill="url(#g2)"/>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="{BORDER}"/>

<circle cx="66" cy="52" r="4.5" fill="{GREEN}"><animate attributeName="opacity" values="1;.25;1" dur="1.8s" repeatCount="indefinite"/></circle>
{text(80, 57, "~/gbcode98  ·  online  ·  Florianópolis, SC", 12.5, MUTED, MONO, 400, "start", 'letter-spacing="1.5"')}

<g clip-path="url(#rv)">
{text(58, 150, "Gabriel Carlos", 80, "url(#name)", SANS, 800, "start", 'letter-spacing="-2"')}
</g>
<rect x="62" y="170" width="0" height="4" rx="2" fill="{VIOLET}"><animate attributeName="width" from="0" to="120" dur=".9s" begin=".9s" fill="freeze"/></rect>
<rect x="188" y="170" width="0" height="4" rx="2" fill="{CYAN}"><animate attributeName="width" from="0" to="36" dur=".6s" begin="1.3s" fill="freeze"/></rect>
{text(62, 206, "ENGENHEIRO DE DADOS SÊNIOR   /   RADAR SAÚDE", 14, VIOLET, MONO, 600, "start", 'letter-spacing="2.5"')}

{text(64, 250, "›", 22, GREEN, MONO, 700)}
{typer_txt}
<g transform="translate(64 290)">
  {text(0, 0, "ETL · AIRFLOW · POSTGRESQL · PYTHON · BI", 12, MUTED, MONO, 400, "start", 'letter-spacing="2.5"')}
</g>

<g>
  <rect x="690" y="70" width="456" height="224" rx="12" fill="{PANEL}" stroke="{BORDER}"/>
  <path d="M690 82 a12 12 0 0 1 12 -12 h432 a12 12 0 0 1 12 12 v18 h-456z" fill="{PANEL2}"/>
  <circle cx="710" cy="86" r="5.5" fill="#ff5f57"/><circle cx="728" cy="86" r="5.5" fill="#febc2e"/><circle cx="746" cy="86" r="5.5" fill="#28c840"/>
  {text(918, 90, "gabriel.py", 12, MUTED, MONO, 400, "middle")}
  {''.join(lines)}
  <rect x="756" y="{128 + last*25 - 13}" width="9" height="16" fill="{VIOLET}" class="cur" opacity="0"><animate attributeName="opacity" from="0" to="1" dur=".1s" begin="2.2s" fill="freeze"/></rect>
</g>
"""
    save("header.svg", svg(W, H, body, "Gabriel Carlos — Engenheiro de Dados Sênior na Radar Saúde"))


# ----------------------------------------------------------------- titles
def title(slug, num, cmd, tag):
    W, H = 880, 50
    body = f"""
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="10" fill="{PANEL}" stroke="{BORDER}"/>
<rect x="0" y="12" width="4" height="26" rx="2" fill="{VIOLET}"/>
{text(22, 31, num, 13, VIOLET, MONO, 700)}
<text x="52" y="31" font-family="{MONO}" font-size="15"><tspan fill="{GREEN}">{PROMPT}</tspan><tspan fill="{MUTED}">:</tspan><tspan fill="{CYAN}">~</tspan><tspan fill="{MUTED}">$ </tspan><tspan fill="{TEXT}" font-weight="700">{esc(cmd)}</tspan></text>
<rect x="{52 + (len(PROMPT + ":~$ ") + len(cmd)) * 9.05 + 4:.1f}" y="18" width="9" height="17" fill="{VIOLET}"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.1s" repeatCount="indefinite"/></rect>
{text(W - 22, 30, tag, 11, MUTED, MONO, 400, "end", 'letter-spacing="2"')}
"""
    save(f"title-{slug}.svg", svg(W, H, body, f"{num} / {cmd}"))


# ----------------------------------------------------------------- about
def about():
    W, H = 880, 330
    para = [
        "Sou engenheiro de dados sênior, com mais de 5 anos em dados",
        "de saúde pública. Mantenho mais de 4.000 pipelines de ETL com dados de mais",
        "de 400 municípios e já reduzi em até 90% o tempo de consultas no PostgreSQL.",
    ]
    rows = [
        ("AGORA", "Engenheiro de Dados Sênior na Radar Saúde · Florianópolis, SC", CYAN),
        ("FORMAÇÃO", "Tecnólogo em Gestão da TI · Estácio", VIOLET),
        ("MBA", "Engenharia de Dados · Estácio (em andamento)", PINK),
        ("CONSTRUINDO", "Um data lake do zero, só com ferramentas open source", GREEN),
        ("FERRAMENTAS", "Python, SQL, Airflow, Power BI, Metabase e Grafana", ORANGE),
    ]
    out = [f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="{PANEL}" stroke="{BORDER}"/>',
           corners(W, H)]
    out.append(f"""<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="12"/></clipPath>
<linearGradient id="sc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{VIOLET}" stop-opacity="0"/><stop offset="1" stop-color="{VIOLET}" stop-opacity=".08"/></linearGradient></defs>
<g clip-path="url(#c)"><rect x="0" y="-70" width="{W}" height="70" fill="url(#sc)"><animateTransform attributeName="transform" type="translate" values="0 0;0 {H+70}" dur="7s" repeatCount="indefinite"/></rect></g>""")
    for i, l in enumerate(para):
        out.append(text(40, 52 + i * 28, l, 18, TEXT))
    out.append(f'<line x1="40" y1="134" x2="{W-40}" y2="134" stroke="{BORDER}"/>'
               f'<rect x="40" y="132" width="0" height="4" rx="2" fill="{VIOLET}"><animate attributeName="width" from="0" to="56" dur="1s" begin=".3s" fill="freeze"/></rect>')
    for i, (k, v, c) in enumerate(rows):
        y = 172 + i * 32
        d = 0.4 + i * 0.15
        out.append(
            f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" dur=".4s" begin="{d:.2f}s" fill="freeze"/>'
            f'<rect x="42" y="{y-10}" width="8" height="8" fill="{c}" transform="rotate(45 46 {y-6})"/>'
            + text(64, y - 1, k, 12, c, MONO, 700, "start", 'letter-spacing="2"')
            + text(200, y, v, 16, TEXT)
            + "</g>"
        )
    save("about-card.svg", svg(W, H, "\n".join(out), "Sobre Gabriel Carlos"))


# ----------------------------------------------------------------- formação e experiência
def formacao():
    W, H = 880, 190
    HC = 84  # faixa do curso, abaixo dos dois cards
    cards = [
        ("TI", "GRADUAÇÃO", "Gestão da TI", "Estácio · tecnólogo",
         "Tecnólogo em Gestão da Tecnologia da Informação", GOLD, "CONCLUÍDO"),
        ("MBA", "PÓS-GRADUAÇÃO", "Engenharia de Dados", "Estácio · MBA",
         "Modelagem dimensional, esquemas estrela e floco de neve e princípios de Big Data", VIOLET, "EM ANDAMENTO"),
    ]
    cw, gap = 430, 20
    out = []
    for i, (big, small, t1, t2, t3, c, status) in enumerate(cards):
        x = i * (cw + gap)
        d = 0.2 + i * 0.2
        st = GREEN if status == "CONCLUÍDO" else ORANGE
        stw = len(status) * 7.2 + 26
        sx = x + cw - 24 - stw
        out.append(f"""<g opacity="0"><animate attributeName="opacity" from="0" to="1" dur=".5s" begin="{d:.1f}s" fill="freeze"/>
<animateTransform attributeName="transform" type="translate" from="0 12" to="0 0" dur=".5s" begin="{d:.1f}s" fill="freeze"/>
<rect x="{x+.5}" y=".5" width="{cw-1}" height="{H-1}" rx="12" fill="{PANEL}" stroke="{BORDER}"/>
<rect x="{x}" y="0" width="{cw}" height="4" rx="2" fill="{c}"/>
<circle cx="{x+52}" cy="62" r="30" fill="{c}" fill-opacity=".12" stroke="{c}" stroke-opacity=".6" stroke-width="2"/>
<circle cx="{x+52}" cy="62" r="36" fill="none" stroke="{c}" stroke-opacity=".25" stroke-dasharray="3 5"><animateTransform attributeName="transform" type="rotate" from="0 {x+52} 62" to="360 {x+52} 62" dur="14s" repeatCount="indefinite"/></circle>
{text(x+52, 71 if len(big) < 3 else 68, big, 24 if len(big) < 3 else 17, c, SANS, 800, "middle")}
{text(x+100, 54, small, 11, c, MONO, 700, "start", 'letter-spacing="2.5"')}
{text(x+100, 78, t1, 17, TEXT, SANS, 700)}
<rect x="{sx}" y="20" width="{stw}" height="22" rx="11" fill="{st}" fill-opacity=".12" stroke="{st}" stroke-opacity=".5"/>
<circle cx="{sx+12}" cy="31" r="3.5" fill="{st}"><animate attributeName="opacity" values="1;.3;1" dur="1.6s" repeatCount="indefinite"/></circle>
{text(sx+stw/2+6, 35, status, 10.5, st, MONO, 700, "middle", 'letter-spacing="1"')}
{text(x+24, 124, t2, 12.5, MUTED, MONO)}
{''.join(text(x+24, 152 + j*19, ln, 13.5, TEXT) for j, ln in enumerate(wrap(t3, 54)[:2]))}
</g>""")
    y = H + 20
    out.append(f"""<g opacity="0"><animate attributeName="opacity" from="0" to="1" dur=".5s" begin="0.6s" fill="freeze"/>
<rect x=".5" y="{y+.5}" width="{W-1}" height="{HC-1}" rx="12" fill="{PANEL}" stroke="{BORDER}"/>
<rect x="0" y="{y+12}" width="4" height="{HC-24}" rx="2" fill="{CYAN}"/>
{text(24, y+30, "CURSO · 10 HORAS · 2026", 11, CYAN, MONO, 700, "start", 'letter-spacing="2.5"')}
{text(24, y+58, "Introdução à 11ª Revisão da Classificação Internacional de Doenças (CID-11)", 16, TEXT, SANS, 700)}
{text(W-24, y+30, "PROFEPI · Ministério da Saúde", 12.5, MUTED, MONO, 400, "end")}
</g>""")
    save("formacao.svg", svg(W, y + HC, "\n".join(out),
                             "Formação: tecnólogo em Gestão da TI pela Estácio (concluído), MBA em Engenharia de Dados pela Estácio (em andamento) e curso de Introdução à CID-11 pelo PROFEPI, do Ministério da Saúde (10 horas, 2026)"))


# ----------------------------------------------------------------- experiência
EXPERIENCIA = [
    # (período, cargo, organização, linhas de descrição, chips, cor, atual)
    ("2025 — atual", "Engenheiro de Dados Sênior", "RADAR SAÚDE",
     ["Mais de 4.000 pipelines de ETL com dados de mais de 400 municípios.",
      "Índices, particionamento e tuning: consultas de 80% a 90% mais rápidas."],
     ["Airflow", "Cron", "PostgreSQL", "Python", "Power BI"], VIOLET, True),
    ("2023 — 2025", "Engenheiro de Dados Pleno", "RADAR SAÚDE",
     ["ETL de ponta a ponta, dashboards e automação da manutenção do banco."],
     ["Power BI", "Metabase", "Grafana", "Python", "Rundeck"], VIOLET, False),
    ("2022 — 2023", "Engenheiro de Dados Júnior", "RADAR SAÚDE",
     ["Prontuários eletrônicos e e-SUS PEC para consultoria, produto e suporte."], [], VIOLET, False),
    ("2022", "Programador", "DEFENSORIA PÚBLICA DE SC",
     ["Manutenção da plataforma dos advogados e extração de dados."], [], CYAN, False),
    ("2020 — 2021", "Estagiário · Cientista de Dados", "SECRETARIA MUNICIPAL DE SAÚDE DE FLORIANÓPOLIS",
     ["Extração, tratamento e dashboards com dados da Celk e do e-SUS PEC."], [], GREEN, False),
]


def experiencia():
    """Linha do tempo no estilo `git log --graph`: período à esquerda, nó no trilho, cargo à direita."""
    W = 880
    gx, cx0 = 196, 224          # trilho e início do conteúdo
    y, items = 92, []
    for per, role, org, desc, stack, c, now in EXPERIENCIA:
        top = y
        y_org, y_role = y, y + 24
        y = y_role
        y_desc = y + 24 if desc else None           # 1ª linha da descrição
        y = y_desc + 21 * (len(desc) - 1) if desc else y
        y_chips = y + 14 if stack else None
        y = y_chips + 24 if stack else y
        items.append((per, role, org, desc, stack, c, now, top, y_org, y_role, y_desc, y_chips))
        y += 34
    H = y - 34 + 30
    out = [f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="{PANEL}" stroke="{BORDER}"/>',
           text(24, 38, "TRAJETÓRIA", 11.5, VIOLET, MONO, 700, "start", 'letter-spacing="2"'),
           f'<text x="{W-24}" y="38" text-anchor="end" font-family="{MONO}" font-size="12.5">'
           f'<tspan fill="{TEXT}" font-weight="700">5+ anos</tspan><tspan fill="{MUTED}"> com dados na área da saúde</tspan></text>',
           f'<line x1="{gx}" y1="{items[0][8]-6}" x2="{gx}" y2="{items[-1][9]}" stroke="{BORDER}" stroke-width="2"/>']
    # trecho da Radar Saúde destacado no trilho
    radar = [it for it in items if it[2] == "RADAR SAÚDE"]
    out.append(f'<line x1="{gx}" y1="{radar[0][8]-6}" x2="{gx}" y2="{radar[-1][8]-6}" stroke="{VIOLET}" stroke-opacity=".55" stroke-width="2"/>')
    for i, (per, role, org, desc, stack, c, now, top, y_org, y_role, y_desc, y_chips) in enumerate(items):
        d = 0.2 + i * 0.15
        node = (f'<circle cx="{gx}" cy="{y_org-5}" r="10" fill="{c}" fill-opacity=".18">'
                f'<animate attributeName="r" values="7;12;7" dur="2s" repeatCount="indefinite"/></circle>' if now else "")
        node += f'<circle cx="{gx}" cy="{y_org-5}" r="6" fill="{PANEL}" stroke="{c}" stroke-width="2.5"/>'
        if now:
            node += f'<circle cx="{gx}" cy="{y_org-5}" r="2.5" fill="{c}"/>'
        g = [node,
             text(gx - 24, y_org, per, 12.5, TEXT if now else MUTED, MONO, 700 if now else 400, "end"),
             text(cx0, y_org, org, 11, c, MONO, 700, "start", 'letter-spacing="2"'),
             text(cx0, y_role, role, 17, TEXT, SANS, 700)]
        if now:
            bx = cx0 + len(org) * 8.6 + 14
            g.append(f'<rect x="{bx:.0f}" y="{y_org-14}" width="62" height="20" rx="10" fill="{GREEN}" fill-opacity=".12" stroke="{GREEN}" stroke-opacity=".5"/>'
                     + text(bx + 31, y_org, "ATUAL", 10.5, GREEN, MONO, 700, "middle", 'letter-spacing="1"'))
        if desc:
            g.extend(text(cx0, y_desc + 21 * k, ln, 14.5, "#b9bccb") for k, ln in enumerate(desc))
        if stack:
            g.append(chips(cx0, y_chips, stack, c, 7, 11))
        out.append(f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" dur=".4s" begin="{d:.2f}s" fill="freeze"/>'
                   + "".join(g) + "</g>")
    alt = "Trajetória: " + "; ".join(f"{r} na {o.title()} ({p.replace(' — ', ' a ')})" for p, r, o, *_ in EXPERIENCIA)
    save("experiencia.svg", svg(W, H, "\n".join(out), alt))


# ----------------------------------------------------------------- project cards
def wrap(s, n):
    words, lines, cur = s.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    return lines


def project(slug, kicker, name, desc, stack, color, status, badge=None, small=False):
    W = 430
    H = 186 if small else 230
    lines = wrap(desc, 50)[: (2 if small else 4)]
    st_color = {"PÚBLICO": GREEN, "EM CONSTRUÇÃO": ORANGE, "PRIVADO": MUTED}.get(status, MUTED)
    stw = len(status) * 7.2 + 26
    out = [f"""<defs><linearGradient id="t" x1="0" x2="1"><stop offset="0" stop-color="{color}" stop-opacity="0"/><stop offset=".5" stop-color="{color}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></linearGradient>
<clipPath id="c"><rect width="{W}" height="{H}" rx="12"/></clipPath>
<radialGradient id="gl" cx="1" cy="0" r=".9"><stop offset="0" stop-color="{color}" stop-opacity=".16"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient></defs>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="{PANEL}" stroke="{BORDER}"/>
<rect width="{W}" height="{H}" rx="12" fill="url(#gl)"/>
<g clip-path="url(#c)"><rect x="-160" y="0" width="160" height="3" fill="url(#t)"><animate attributeName="x" values="-160;{W};{W}" keyTimes="0;.6;1" dur="4s" repeatCount="indefinite"/></rect></g>
{text(24, 36, kicker, 11, color, MONO, 700, "start", 'letter-spacing="2.5"')}
{text(24, 70, name, 25, TEXT, SANS, 800)}
<rect x="{W-24-stw}" y="20" width="{stw}" height="22" rx="11" fill="{st_color}" fill-opacity=".12" stroke="{st_color}" stroke-opacity=".5"/>
<circle cx="{W-24-stw+12}" cy="31" r="3.5" fill="{st_color}"><animate attributeName="opacity" values="1;.3;1" dur="1.6s" repeatCount="indefinite"/></circle>
{text(W-24-stw/2+6, 35, status, 10.5, st_color, MONO, 700, "middle", 'letter-spacing="1"')}"""]
    if badge:
        bx = 24 + len(name) * 14.2 + 14
        out.append(f'<g transform="translate({bx:.0f} 52)"><rect width="112" height="24" rx="12" fill="{GOLD}" fill-opacity=".10" stroke="{SILVER}" stroke-opacity=".7"/>'
                   f'<circle cx="16" cy="12" r="7" fill="{SILVER}"/>' + text(16, 16, "2", 10, BG, SANS, 800, "middle")
                   + text(30, 16.5, badge, 10.5, SILVER, MONO, 700, "start", 'letter-spacing="1"') + "</g>")
    for i, l in enumerate(lines):
        out.append(text(24, 100 + i * 22, l, 14.5, "#b9bccb"))
    out.append(chips(24, H - 44, stack, color, 7, 11))
    save(f"project-{slug}.svg", svg(W, H, "\n".join(out), f"{name}: {desc}"))


PUBLIC = [
    ("voos", "MACHINE LEARNING · AVIAÇÃO", "Meu voo vai atrasar?",
     "Chance de atraso de voos no Brasil, com 2,2 milhões de voos da ANAC e a previsão do tempo. Tem painel no ar, API e retreino mensal automático.",
     ["Python", "LightGBM", "DuckDB", "FastAPI", "Docker"], CYAN, "PÚBLICO", None),
    ("onibus", "STREAMING · TRANSPORTE PÚBLICO", "Ônibus de SP ao vivo",
     "Lakehouse com o GPS dos ônibus de São Paulo: dados a cada 30 segundos, camadas bronze, silver e gold e painel com mapa ao vivo.",
     ["Redpanda", "Spark", "Iceberg", "dbt", "Dagster"], GREEN, "PÚBLICO", None),
    ("datalake", "DATA LAKE · ENERGIA E CLIMA", "Data Lake DuckDB",
     "Dados reais do ONS, IBGE e Open-Meteo em camadas bronze, silver e gold no S3, com DuckDB, orquestração no Airflow e painel em Streamlit.",
     ["Python", "DuckDB", "Airflow", "Streamlit"], VIOLET, "PÚBLICO", None),
    ("gatito", "BI · VAREJO PET", "Gatito Petshop",
     "Dashboard em Power BI para um petshop: faturamento por ano e por marca, controle de estoque, perfil dos clientes e média de pets por cliente.",
     ["Power BI", "Excel", "Google Sheets"], CYAN, "PÚBLICO", None),
    ("etl-r", "ETL · DESAFIO TÉCNICO", "ETL com R",
     "Pipeline que junta vendas em CSV com produtos de um SQLite, calcula o faturamento, grava em Parquet e gera gráficos por categoria e por mês.",
     ["R", "SQLite", "Parquet"], GREEN, "PÚBLICO", None),
    ("pos", "ESTUDOS · MODELAGEM", "MBA em Eng. de Dados",
     "Anotações e exemplos do MBA: modelagem dimensional, esquemas estrela e floco de neve, 5W3H e princípios de Big Data.",
     ["Modelagem dimensional", "Big Data"], ORANGE, "PÚBLICO", None),
]
SMALL = [
    ("sqls", "SQL · POSTGRESQL", "SQLs em Geral",
     "Triggers, transações, cursores, eventos e tratamento de erros em PL/pgSQL.", ["PostgreSQL", "PL/pgSQL"], PINK, "PÚBLICO"),
    ("trainingdb", "POSTGRES · DOCKER", "trainingdb",
     "Banco para treinar SQL, com configuração e controle de logs no PostgreSQL, rodando em Docker.", ["PostgreSQL", "Docker"], PINK, "PÚBLICO"),
]


# ----------------------------------------------------------------- stack
STACK = [
    ("LINGUAGENS", ["Python", "SQL", "PL/pgSQL", "R"], VIOLET),
    ("BANCOS DE DADOS", ["PostgreSQL", "MySQL", "Oracle", "MongoDB", "SQLite", "DuckDB"], CYAN),
    ("ENGENHARIA DE DADOS", ["ETL", "Airflow", "Data Warehouse", "Modelagem dimensional", "Data Lake", "MinIO", "Pandas"], GREEN),
    ("STREAMING E LAKEHOUSE", ["Spark", "Kafka (Redpanda)", "Iceberg", "dbt", "Trino", "Dagster"], GOLD),
    ("MACHINE LEARNING", ["LightGBM", "scikit-learn", "PyTorch"], SILVER),
    ("BI E VISUALIZAÇÃO", ["Power BI", "Metabase", "Grafana", "Streamlit", "Plotly", "Excel"], PINK),
    ("FERRAMENTAS", ["Git", "GitHub Actions", "Docker", "FastAPI", "Linux", "Cron", "Rundeck", "Azure"], ORANGE),
    ("DADOS DE SAÚDE", ["CID-11", "e-SUS PEC", "Prontuário eletrônico (Celk)"], VIOLET),
]


def stack():
    W = 880
    x0, x_max, gap, row_gap = 64, W - 40, 8, 32
    rows, y = [], 48
    for label, items, color in STACK:
        y_label = y
        x, cy, parts = x0, y + 14, []
        for it in items:
            b, w = chip(0, 0, it, color, 12)
            if x + w > x_max:  # quebra a linha de chips se não couber
                x, cy = x0, cy + 32
            parts.append(chip(x, cy, it, color, 12)[0])
            x += w + gap
        rows.append((label, color, y_label, "".join(parts)))
        y = cy + 24 + row_gap
    H = y - row_gap + 32
    out = [f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="{PANEL}" stroke="{BORDER}"/>',
           corners(W, H)]
    for i, (label, color, yl, parts) in enumerate(rows):
        d = 0.2 + i * 0.15
        if i:
            out.append(f'<line x1="40" y1="{yl-22}" x2="{W-40}" y2="{yl-22}" stroke="{BORDER}" stroke-dasharray="2 6"/>')
        out.append(
            f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" dur=".4s" begin="{d:.2f}s" fill="freeze"/>'
            f'<rect x="42" y="{yl-10}" width="8" height="8" fill="{color}" transform="rotate(45 46 {yl-6})"/>'
            + text(64, yl - 1, label, 12, color, MONO, 700, "start", 'letter-spacing="2"')
            + text(W - 40, yl - 1, f"{len(STACK[i][1]):02d}", 11, MUTED, MONO, 400, "end", 'letter-spacing="1"')
            + parts + "</g>"
        )
    alt = ". ".join(f"{lab.capitalize()}: {', '.join(its)}" for lab, its, _ in STACK)
    save("stack.svg", svg(W, H, "\n".join(out), alt))


# ----------------------------------------------------------------- footer
def footer():
    W, H = 1200, 150
    body = f"""
<defs><linearGradient id="w" x1="0" x2="1"><stop offset="0" stop-color="{VIOLET2}"/><stop offset="1" stop-color="{CYAN}"/></linearGradient></defs>
<path fill="url(#w)" fill-opacity=".18" d="M0 70 C 200 30 400 110 600 70 S 1000 30 1200 70 V150 H0Z">
  <animate attributeName="d" dur="9s" repeatCount="indefinite" values="M0 70 C 200 30 400 110 600 70 S 1000 30 1200 70 V150 H0Z;M0 80 C 200 110 400 30 600 80 S 1000 110 1200 60 V150 H0Z;M0 70 C 200 30 400 110 600 70 S 1000 30 1200 70 V150 H0Z"/></path>
<path fill="url(#w)" fill-opacity=".35" d="M0 100 C 250 80 450 130 650 100 S 1000 80 1200 105 V150 H0Z">
  <animate attributeName="d" dur="7s" repeatCount="indefinite" values="M0 100 C 250 80 450 130 650 100 S 1000 80 1200 105 V150 H0Z;M0 105 C 250 125 450 85 650 108 S 1000 125 1200 95 V150 H0Z;M0 100 C 250 80 450 130 650 100 S 1000 80 1200 105 V150 H0Z"/></path>
<text x="600" y="34" text-anchor="middle" font-family="{MONO}" font-size="14"><tspan fill="{GREEN}">✓</tspan><tspan fill="{MUTED}">  pipeline concluído · </tspan><tspan fill="{TEXT}">obrigado pela visita</tspan><tspan fill="{VIOLET}"> ▌</tspan></text>
"""
    save("footer.svg", svg(W, H, body, "Obrigado pela visita"))


if __name__ == "__main__":
    header()
    for slug, num, cmd, tag in [
        ("about", "01", "whoami", "SOBRE"),
        ("exp", "02", "git log --graph carreira", "EXPERIÊNCIA"),
        ("edu", "03", "cat formacao.log", "FORMAÇÃO"),
        ("projects", "04", "ls projetos/ --destaque", "PROJETOS"),
        ("stack", "05", "cat stack.json", "TECNOLOGIAS"),
        ("stats", "06", "git log --stat --all", "ATIVIDADE"),
        ("contact", "07", "./contato.sh", "CONTATO"),
    ]:
        title(slug, num, cmd, tag)
    about()
    experiencia()
    formacao()
    for p in PUBLIC:
        project(*p)
    for p in SMALL:
        project(*p, small=True)
    stack()
    footer()
    print("ok")
