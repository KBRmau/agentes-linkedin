"""Sorteia o horário de amanhã de cada rotina do LinkedIn dentro da sua faixa.

Agendadores do OpenBot só aceitam horário fixo ou cron. Uma rotina noturna roda
este script e regrava o cron de cada rotina com o horário sorteado, para os
horários mudarem todo dia. As faixas não devem se sobrepor: assim duas rotinas
nunca usam a sessão do LinkedIn ao mesmo tempo.

Uso:  python sortear_horarios.py [sorteador.json]
Config: copie sorteador.example.json para sorteador.json e troque os ids pelos
ids reais (openbot.list_agents e openbot.list_routines).
Saída: JSON com nome, agentId, routineId, horario e cron de cada rotina.
"""
import json
import secrets
import sys
from pathlib import Path


def minutos(hhmm: str) -> int:
    h, m = hhmm.split(":")
    return int(h) * 60 + int(m)


def main() -> None:
    cfg = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("sorteador.json")
    faixas = json.loads(cfg.read_text(encoding="utf-8"))
    ordenadas = sorted(faixas, key=lambda f: minutos(f["inicio"]))
    for a, b in zip(ordenadas, ordenadas[1:]):
        if minutos(a["fim"]) >= minutos(b["inicio"]):
            sys.exit(f"faixas sobrepostas: {a['nome']} e {b['nome']}")
    saida = []
    for f in faixas:
        ini, fim = minutos(f["inicio"]), minutos(f["fim"])
        t = ini + secrets.randbelow(fim - ini + 1)
        h, m = divmod(t, 60)
        saida.append({
            "nome": f["nome"],
            "agentId": f["agentId"],
            "routineId": f["routineId"],
            "horario": f"{h:02d}:{m:02d}",
            "cron": f"{m} {h} * * {f.get('dias', '*')}",
        })
    print(json.dumps(saida, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
