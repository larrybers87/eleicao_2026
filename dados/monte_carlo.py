import json, random
from collections import defaultdict

d = json.load(open('teses.json', encoding='utf-8'))
cand_ids = [c['id'] for c in d['candidatos']]
perguntas = d['perguntas']

N = 40000
SKIP_PROB = 0.05        # chance de pular uma pergunta
IMPORTANTE_PROB = 0.15  # chance de marcar "importante para mim" numa tese respondida

random.seed(42)

def simulate_user():
    numer = defaultdict(float)
    denom = defaultdict(float)
    for p in perguntas:
        if random.random() < SKIP_PROB:
            continue
        if p['tipo'] == 'tese':
            uval = random.choice([1, 0, -1])  # concorda, neutro, discorda
            importante = random.random() < IMPORTANTE_PROB
            mult = 2 if importante else 1
            for cid, pos in p['posicoes'].items():
                if pos['stance'] == 'sem_posicao':
                    continue
                cval = {'concorda':1, 'neutro':0, 'discorda':-1}[pos['stance']]
                sim = 2 - abs(uval - cval)
                peso = pos['peso']
                numer[cid] += sim * peso * mult
                denom[cid] += 2 * peso * mult
        else:  # multipla_escolha
            opcoes = p['opcoes']
            # maximo proprio de cada candidato nesta pergunta (nao o maximo global) -
            # usar o maximo global penaliza candidatos com alinhamento fraco (peso 1)
            # mesmo quando corretamente presentes na pergunta (bug documentado no projeto)
            own_max = defaultdict(int)
            for o in opcoes:
                for cid, w in o['candidatos_alinhados'].items():
                    own_max[cid] = max(own_max[cid], w)
            participantes = set(own_max.keys())
            if not participantes:
                continue
            escolhida = random.choice(opcoes)
            for cid in participantes:
                denom[cid] += own_max[cid]
                numer[cid] += escolhida['candidatos_alinhados'].get(cid, 0)
    result = {}
    for cid in cand_ids:
        if denom[cid] > 0:
            result[cid] = 100 * numer[cid] / denom[cid]
        else:
            result[cid] = None
    return result

# Convergencia em 1k / 5k / 10k / 40k
checkpoints = [1000, 5000, 10000, 40000]
acc = defaultdict(list)
means_at_checkpoint = {}

for i in range(1, N+1):
    r = simulate_user()
    for cid in cand_ids:
        if r[cid] is not None:
            acc[cid].append(r[cid])
    if i in checkpoints:
        means_at_checkpoint[i] = {cid: (sum(acc[cid])/len(acc[cid]) if acc[cid] else None) for cid in cand_ids}

print("=== Convergência (média de compatibilidade em respostas aleatórias) ===")
for cp in checkpoints:
    print(f"\n-- N={cp} --")
    for cid in sorted(cand_ids, key=lambda c: -(means_at_checkpoint[cp][c] or 0)):
        v = means_at_checkpoint[cp][cid]
        nresp = len(acc[cid][:cp])
        print(f"  {cid:12s}: {v:.2f}%  (n_efetivo~{len(acc[cid])})" if v is not None else f"  {cid:12s}: sem dados")

# Estatística final com IC 95%
import math
print("\n=== Resultado final (N=40000) com IC 95% ===")
final = {}
for cid in cand_ids:
    vals = acc[cid]
    n = len(vals)
    mean = sum(vals)/n
    var = sum((x-mean)**2 for x in vals)/(n-1)
    se = math.sqrt(var/n)
    ci = 1.96*se
    final[cid] = (mean, ci, n)

for cid in sorted(cand_ids, key=lambda c: -final[c][0]):
    mean, ci, n = final[cid]
    print(f"  {cid:12s}: {mean:6.2f}% ± {ci:.2f}  (n={n})")
