# -*- coding: utf-8 -*-
"""
Gera dados/candidatos_perfis.json a partir de dados/build_data.py (736
propostas, 12 candidatos, mesma fonte da planilha analise_planos_governo.xlsx).

Este JSON alimenta só a aba de CONSULTA "Perfil dos Candidatos" do
front-end — não tem relação com teses.json nem com o cálculo de
compatibilidade do questionário (ver nota em App.tsx / PerfisScreen.tsx).

Uso: python build_perfis.py
Saída: dados/candidatos_perfis.json (depois sincronizar com
       `npm run sync-data` -- ver scripts/sync-data.ts, que precisa ser
       adaptado ou este arquivo copiado manualmente pra src/data/).
"""
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# --- 1. Carrega ROWS de build_data.py -------------------------------------
spec = importlib.util.spec_from_file_location("build_data", os.path.join(HERE, "build_data.py"))
_bd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(_bd)
ROWS = _bd.ROWS

# --- 2. Nome completo (como aparece em build_data.py) -> id (como em teses.json) ---
CANDIDATO_ID = {
    "Augusto Cury (AVANTE)": "cury",
    "Clariana Barão (DC)": "dc",
    "Edmilson Costa (PCB)": "pcb",
    "Flávio Bolsonaro (PL)": "bolsonaro",
    "Hertz Dias (PSTU)": "pstu",
    "Lula (PT e coligação)": "lula",
    "Renan Santos (Missão)": "missao",
    "Romeu Zema (NOVO)": "zema",
    "Ronaldo Caiado (PSD)": "caiado",
    "Rui Costa Pimenta (PCO)": "pco",
    "Samara Martins / Leonardo Péricles (UP)": "up",
    "Wilson Grassi (Democrata)": "grassi",
}

# --- 3. Mapeamento dos 60 rótulos originais de eixo -> 18 macro-eixos -------
# Mesmo agrupamento já usado na seção 3 de analise_planos_governo.md.
MACRO_EIXOS = [
    "Finanças Públicas e Tributação",
    "Trabalho e Emprego",
    "Segurança Pública",
    "Direitos e Costumes",
    "Educação",
    "Saúde",
    "Reforma Institucional",
    "Agropecuária e Terras Indígenas",
    "Meio Ambiente",
    "Infraestrutura",
    "Desenvolvimento Econômico",
    "Ciência, Tecnologia e Estado Digital",
    "Combate à Corrupção",
    "Gestão Pública",
    "Cultura",
    "Defesa Nacional",
    "Política Externa",
    "Desenvolvimento Social e Habitação",
]

EIXO_MAP = {
    "Finanças Públicas": "Finanças Públicas e Tributação",
    "Política Fiscal": "Finanças Públicas e Tributação",
    "Política Fiscal e Institucional": "Finanças Públicas e Tributação",

    "Trabalho e Emprego": "Trabalho e Emprego",
    "Trabalho e Renda": "Trabalho e Emprego",
    "Previdência": "Trabalho e Emprego",
    "Previdência e Desburocratização": "Trabalho e Emprego",

    "Segurança Pública": "Segurança Pública",

    "Direitos": "Direitos e Costumes",
    "Direitos das Mulheres": "Direitos e Costumes",
    "Mulheres e Crianças": "Direitos e Costumes",
    "Racismo": "Direitos e Costumes",
    "Pessoas com Deficiência": "Direitos e Costumes",
    "Liberdade de Expressão": "Direitos e Costumes",
    "Juventude": "Direitos e Costumes",
    "Comunicação": "Direitos e Costumes",

    "Educação": "Educação",

    "Saúde": "Saúde",

    "Reforma Institucional": "Reforma Institucional",
    "Estado e Instituições": "Reforma Institucional",
    "Reforma do Estado": "Reforma Institucional",
    "Reforma Política": "Reforma Institucional",
    "Pacto Federativo": "Reforma Institucional",

    "Agropecuária": "Agropecuária e Terras Indígenas",
    "Agronegócio": "Agropecuária e Terras Indígenas",
    "Terra e Reforma Agrária": "Agropecuária e Terras Indígenas",
    "Povos Indígenas e Quilombolas": "Agropecuária e Terras Indígenas",

    "Meio Ambiente": "Meio Ambiente",
    "Região Amazônica": "Meio Ambiente",

    "Infraestrutura": "Infraestrutura",
    "Mobilidade Urbana": "Infraestrutura",
    "Saneamento": "Infraestrutura",
    "Energia": "Infraestrutura",
    "Mineração": "Infraestrutura",

    "Desenvolvimento Econômico": "Desenvolvimento Econômico",
    "Economia": "Desenvolvimento Econômico",
    "Economia e Estatizações": "Desenvolvimento Econômico",
    "Indústria": "Desenvolvimento Econômico",
    "Empreendedorismo": "Desenvolvimento Econômico",

    "Ciência e Tecnologia": "Ciência, Tecnologia e Estado Digital",
    "Tecnologia e Estado Digital": "Ciência, Tecnologia e Estado Digital",
    "Tecnologia e Inovação": "Ciência, Tecnologia e Estado Digital",

    "Combate à Corrupção": "Combate à Corrupção",

    "Gestão Pública": "Gestão Pública",
    "Estado e Gestão Pública": "Gestão Pública",
    "Nota Metodológica": "Gestão Pública",

    "Cultura": "Cultura",
    "Esporte": "Cultura",
    "Turismo": "Cultura",

    "Defesa Nacional": "Defesa Nacional",
    "Soberania Nacional": "Defesa Nacional",

    "Política Externa": "Política Externa",
    "Política Externa e Soberania": "Política Externa",
    "Relações Exteriores": "Política Externa",
    "Relações Internacionais": "Política Externa",

    "Desenvolvimento Social": "Desenvolvimento Social e Habitação",
    "Habitação": "Desenvolvimento Social e Habitação",
    "Moradia": "Desenvolvimento Social e Habitação",
    "Assistência Social": "Desenvolvimento Social e Habitação",
    "Proteção Social": "Desenvolvimento Social e Habitação",
}

# --- 4. Resumos curtos por candidato (2-4 frases), sintetizados a partir de
# analise_planos_governo.md (seções 2 "Panorama geral", 4 "Comparação por
# espectro político" e 5 "Destaques por candidato") — não são texto novo,
# são síntese fiel do que já está documentado ali. -------------------------
RESUMOS = {
    "lula": (
        "Programa de continuidade de mandato, fortemente ancorado em políticas e leis já "
        "vigentes (Nova Indústria Brasil, Novo Arcabouço Fiscal, Lei Antifacção de 2026). "
        "É o único candidato do levantamento sem nenhuma proposta classificada como 🔴 ou 🟣 "
        "— reflexo de um plano que amplia programas já testados em vez de propor rupturas "
        "institucionais."
    ),
    "zema": (
        "Maior volume de propostas do levantamento (199, mais de um quarto do total), com "
        "plano detalhado ao nível de instrumento legal, cronograma e métrica, de orientação "
        "liberal-conservadora — menos Estado na economia, mais competência para estados e "
        "municípios. Concentra a maior parte de seus pontos 🔴 em mudanças de competência "
        "federativa (distribuição de gás, tipificação penal por estado, restrição de "
        "competências do STF) que na prática exigiriam Emenda Constitucional."
    ),
    "caiado": (
        "Documento mais extenso do levantamento em número de linhas, com propostas técnicas "
        "detalhadas organizadas em 26 \"Temas\" numerados. Os pontos mais sensíveis "
        "concentram-se em segurança pública — regime de \"terrorismo doméstico\" e execução "
        "de pena após condenação em segunda instância, que contraria precedente vinculante "
        "do STF (ADCs 43/44/54)."
    ),
    "bolsonaro": (
        "Plano estruturado em 9 macro-capítulos de tom de campanha (\"Brasil sem Medo\", "
        "\"Brasil que Prospera\" etc.), com forte ênfase em segurança pública e endurecimento "
        "penal. Os pontos vermelhos do documento concentram-se nesse eixo — maioridade penal, "
        "castração química, fim de progressão de regime para hediondos, pena quadruplicada "
        "para roubo de celular — mudanças que esbarram em cláusulas pétreas ou vedações "
        "constitucionais expressas."
    ),
    "missao": (
        "O programa de segurança pública (\"Prendeu, Matou\") é o núcleo do plano e concentra "
        "a maior densidade de propostas 🔴 do levantamento — inversão do ônus da prova, "
        "federalização automática de casos e doutrina do \"inimigo\" aplicada ao direito "
        "penal. Fora da segurança, o \"Marco Gerencial Nacional\" (tutela federal sobre gastos "
        "municipais) tensiona a autonomia municipal, cláusula pétrea federativa."
    ),
    "grassi": (
        "Um dos documentos mais \"auditáveis\" do levantamento: 14 eixos numerados, cada um "
        "fechado com quadro padronizado de instrumento, indicador e prazo, com distinção "
        "explícita entre o que já é lei vigente e o que é proposta nova. Sem nenhuma proposta "
        "🔴 ou 🟣 na releitura completa — o próprio texto separa o que poderia ir a plebiscito "
        "do que é cláusula pétrea intocável."
    ),
    "cury": (
        "Plano de perfil tecnocrático-outsider, estruturado em 20 teses numeradas e 18 "
        "projetos temáticos. Praticamente todo o documento é 🟢/🟡; o único ponto vermelho é "
        "a proposta de mandato de 8 anos para ministros do STF escolhidos pelas próprias "
        "classes profissionais, mais ampla que as PECs hoje em tramitação no Congresso."
    ),
    "pcb": (
        "Programa estruturado em transformações amplas na política, economia e área social, "
        "com forte concentração de propostas 🔴 no eixo de reforma institucional — Assembleia "
        "Constituinte não eleitoral, extinção do Senado, monopólio estatal de "
        "telecomunicações (que a Constituição veda tanto ao setor privado quanto ao Estado). "
        "Também propõe estatização de bancos e empresas de defesa sem previsão de indenização."
    ),
    "pco": (
        "Documento curto (20 propostas) estruturado como ruptura declarada com a ordem "
        "vigente: extinção do STF com eleição direta da magistratura, dissolução da Polícia "
        "Militar substituída por comitês de autodefesa, cassação de concessões de mídia sem "
        "processo prévio. É o único candidato do levantamento sem nenhuma proposta "
        "classificada como 🟢."
    ),
    "up": (
        "Programa de ruptura com a ordem econômica vigente — estatização geral da economia e "
        "do sistema bancário, controle estatal de preços — construído a partir da fusão de um "
        "flyer curto com o programa completo do partido. Tem a maior densidade de propostas "
        "🟣 do levantamento (contradições internas e erros factuais, como a promessa de "
        "\"romper tratados com a OTAN\", da qual o Brasil não é membro)."
    ),
    "pstu": (
        "Programa estruturado por grandes blocos temáticos (estatização, trabalho, serviços "
        "públicos, combate às opressões), com expropriação sem indenização como eixo "
        "recorrente — mineração, petróleo, sistema financeiro, reservas de ouro. O ponto mais "
        "sensível do plano de segurança é o incentivo à auto-organização popular armada, sem "
        "desenho institucional que evite leitura como aval a justiça pelas próprias mãos."
    ),
    "dc": (
        "O documento mais curto e genérico do levantamento (16 propostas representativas, sem "
        "metas numéricas — o próprio texto se define como \"versão estruturada para "
        "desenvolvimento programático\" a ser calibrada depois). Sem nenhuma proposta 🔴 ou 🟣 "
        "identificada, mas a maioria dos itens é 🟡 por vaguidão estrutural, não por problema "
        "jurídico específico."
    ),
}

# --- 5. Legenda das cores (texto da metodologia, seção 1 do .md) ----------
METODOLOGIA = {
    "texto": (
        "Cada proposta com conteúdo concreto e \"colorável\" dos planos de governo dos 12 "
        "candidatos com registro válido no TSE foi lida e classificada por uma análise "
        "jurídica independente, sem vínculo partidário. Em temas político-ideológicos "
        "(aborto, armas, papel do Estado na economia, modelo de segurança pública etc.) a "
        "classificação não emite opinião — o julgamento categórico é reservado a pontos "
        "factuais e jurídicos (ex.: \"isso exige PEC porque atinge cláusula pétrea do art. "
        "60, §4º, CF\"). Esta aba é só consulta: não influencia o cálculo de compatibilidade "
        "do questionário."
    ),
    "cores": [
        {"cor": "🟢", "nome": "Verde", "descricao": "Proposta bem formulada, dentro do ordenamento jurídico vigente."},
        {"cor": "🟡", "nome": "Amarelo", "descricao": "Legal, mas com problema de custeio não equacionado, vaguidão de implementação, ou tema legitimamente contestado (divergência ideológica, não jurídica)."},
        {"cor": "🔴", "nome": "Vermelho", "descricao": "Inconstitucional tal como redigida, fere direito fundamental de alguém, ou exige Emenda Constitucional para alterar cláusula pétrea."},
        {"cor": "🟣", "nome": "Roxo", "descricao": "Mal redigida, internamente incoerente, ou impraticável como política pública, independentemente de constitucionalidade."},
    ],
}

# --- 6. Monta a estrutura final --------------------------------------------
por_candidato = {cid: {"eixos": {}, "stats": {"🟢": 0, "🟡": 0, "🔴": 0, "🟣": 0}} for cid in CANDIDATO_ID.values()}

erros = []
for row in ROWS:
    nome_completo = row["Candidato"]
    cid = CANDIDATO_ID.get(nome_completo)
    if cid is None:
        erros.append(f"Candidato não mapeado: {nome_completo!r}")
        continue

    eixo_raw = row["Eixo"]
    macro = EIXO_MAP.get(eixo_raw)
    if macro is None:
        erros.append(f"Eixo não mapeado: {eixo_raw!r} (candidato {nome_completo})")
        continue

    cor = row["Cor"]
    if cor not in por_candidato[cid]["stats"]:
        erros.append(f"Cor inválida: {cor!r}")
        continue

    por_candidato[cid]["stats"][cor] += 1
    por_candidato[cid]["eixos"].setdefault(macro, []).append({
        "localizacao": row["Localizacao"],
        "proposta": row["Proposta"],
        "cor": cor,
        "analise": row["Analise"],
        "comparacao": row.get("Comparacao", "") or "",
    })

if erros:
    sys.stderr.write("\n".join(erros) + "\n")
    sys.exit(1)

candidatos_out = []
for nome_completo, cid in CANDIDATO_ID.items():
    dados = por_candidato[cid]
    eixos_out = [
        {"eixo": macro, "propostas": dados["eixos"][macro]}
        for macro in MACRO_EIXOS
        if macro in dados["eixos"]
    ]
    total = sum(dados["stats"].values())
    candidatos_out.append({
        "id": cid,
        "resumo": RESUMOS[cid],
        "totalPropostas": total,
        "stats": dados["stats"],
        "eixos": eixos_out,
    })

out = {
    "macroEixos": MACRO_EIXOS,
    "metodologia": METODOLOGIA,
    "candidatos": candidatos_out,
}

out_path = os.path.join(HERE, "candidatos_perfis.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)

total_propostas = sum(c["totalPropostas"] for c in candidatos_out)
print(f"OK: {out_path}")
print(f"{len(candidatos_out)} candidatos, {total_propostas} propostas classificadas, {len(MACRO_EIXOS)} macro-eixos.")
