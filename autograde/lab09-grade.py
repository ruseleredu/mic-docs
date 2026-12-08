#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Autograder gerado por gen_grade.py a partir dos <CommitPoint/> do MDX da aula.
Complete os `checks` de cada tarefa (as descricoes e pontos ja vieram do MDX).

Variaveis de ambiente:
    REPO_DIR  -> caminho do repo do grupo ja clonado (default ".")
    STUDENT   -> identificacao (ex.: "ORG/lab00-grupo-a"); so o final aparece.
"""
import os, re, subprocess, tempfile, shutil, pathlib, sys, time

MOTOR_VERSAO = 2  # >= 2: reporta o progresso de cada tarefa/check no stderr

REPO = os.environ.get("REPO_DIR", ".")
STUDENT = os.environ.get("STUDENT", "grupo")
GROUP = STUDENT.rsplit("/", 1)[-1]

# =====================================================================
# Rubrica gerada automaticamente. Ajuste os `checks` conforme necessario.
# Tipos de verificacao: contem | nao_contem | compila
# =====================================================================
TAREFAS = [
  # T1 — arquivos: platformio.ini CMakeLists.txt sdkconfig.defaults merge_firmware.py wokwi.toml src/CMakeLists.txt src/main.c evidencias/t1-build.txt evidencias/t1-serial.txt
  {"token": "T1", "nome": "Projeto ESP-IDF", "pontos": 10, "checks": [
      # TODO: defina as verificacoes desta tarefa
      # ajuste o "padrao" (regex) de cada arquivo; r"\S" = existe e nao esta vazio
      {"tipo": "contem", "arquivo": "platformio.ini", "padrao": r"\S", "desc": "platformio.ini existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "CMakeLists.txt", "padrao": r"\S", "desc": "CMakeLists.txt existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "sdkconfig.defaults", "padrao": r"\S", "desc": "sdkconfig.defaults existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "merge_firmware.py", "padrao": r"\S", "desc": "merge_firmware.py existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "wokwi.toml", "padrao": r"\S", "desc": "wokwi.toml existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "src/CMakeLists.txt", "padrao": r"\S", "desc": "src/CMakeLists.txt existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "src/main.c", "padrao": r"\S", "desc": "src/main.c existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "evidencias/t1-build.txt", "padrao": r"\S", "desc": "evidencias/t1-build.txt existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "evidencias/t1-serial.txt", "padrao": r"\S", "desc": "evidencias/t1-serial.txt existe e nao esta vazio"},
      {"tipo": "compila", "desc": "projeto compila"},
  ]},
  # T2 — arquivos: dependencies.lock src/CMakeLists.txt src/idf_component.yml src/config.h src/rede.h src/rede.c src/main.c evidencias/t2-serial.txt evidencias/t2-mqtt.txt
  {"token": "T2", "nome": "Wi-Fi e MQTT por eventos", "pontos": 20, "checks": [
      # TODO: defina as verificacoes desta tarefa
      # ajuste o "padrao" (regex) de cada arquivo; r"\S" = existe e nao esta vazio
      {"tipo": "contem", "arquivo": "dependencies.lock", "padrao": r"\S", "desc": "dependencies.lock existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "src/CMakeLists.txt", "padrao": r"\S", "desc": "src/CMakeLists.txt existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "src/idf_component.yml", "padrao": r"\S", "desc": "src/idf_component.yml existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "src/config.h", "padrao": r"\S", "desc": "src/config.h existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "src/rede.h", "padrao": r"\S", "desc": "src/rede.h existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "src/rede.c", "padrao": r"\S", "desc": "src/rede.c existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "src/main.c", "padrao": r"\S", "desc": "src/main.c existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "evidencias/t2-serial.txt", "padrao": r"\S", "desc": "evidencias/t2-serial.txt existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "evidencias/t2-mqtt.txt", "padrao": r"\S", "desc": "evidencias/t2-mqtt.txt existe e nao esta vazio"},
      {"tipo": "compila", "desc": "projeto compila"},
  ]},
  # T3 — arquivos: src/CMakeLists.txt src/sensores.h src/sensores.c src/main.c evidencias/t3-mqtt.txt
  {"token": "T3", "nome": "Fila, timers e sensores", "pontos": 20, "checks": [
      # TODO: defina as verificacoes desta tarefa
      # ajuste o "padrao" (regex) de cada arquivo; r"\S" = existe e nao esta vazio
      {"tipo": "contem", "arquivo": "src/CMakeLists.txt", "padrao": r"\S", "desc": "src/CMakeLists.txt existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "src/sensores.h", "padrao": r"\S", "desc": "src/sensores.h existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "src/sensores.c", "padrao": r"\S", "desc": "src/sensores.c existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "src/main.c", "padrao": r"\S", "desc": "src/main.c existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "evidencias/t3-mqtt.txt", "padrao": r"\S", "desc": "evidencias/t3-mqtt.txt existe e nao esta vazio"},
      {"tipo": "compila", "desc": "projeto compila"},
  ]},
  # T4 — arquivos: src/atuadores.h src/atuadores.c src/main.c evidencias/t4-mqtt.txt evidencias/t4-pwm.png
  {"token": "T4", "nome": "PWM com LEDC e os modos de operacao", "pontos": 15, "checks": [
      # TODO: defina as verificacoes desta tarefa
      # ajuste o "padrao" (regex) de cada arquivo; r"\S" = existe e nao esta vazio
      {"tipo": "contem", "arquivo": "src/atuadores.h", "padrao": r"\S", "desc": "src/atuadores.h existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "src/atuadores.c", "padrao": r"\S", "desc": "src/atuadores.c existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "src/main.c", "padrao": r"\S", "desc": "src/main.c existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "evidencias/t4-mqtt.txt", "padrao": r"\S", "desc": "evidencias/t4-mqtt.txt existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "evidencias/t4-pwm.png", "padrao": r"\S", "desc": "evidencias/t4-pwm.png existe e nao esta vazio"},
      {"tipo": "compila", "desc": "projeto compila"},
  ]},
  # T5 — arquivos: src/tela.h src/tela.c src/main.c evidencias/t5-oled.png evidencias/t5-nodered.png
  {"token": "T5", "nome": "Tela e o Node-RED do Lab 08", "pontos": 15, "checks": [
      # TODO: defina as verificacoes desta tarefa
      # ajuste o "padrao" (regex) de cada arquivo; r"\S" = existe e nao esta vazio
      {"tipo": "contem", "arquivo": "src/tela.h", "padrao": r"\S", "desc": "src/tela.h existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "src/tela.c", "padrao": r"\S", "desc": "src/tela.c existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "src/main.c", "padrao": r"\S", "desc": "src/main.c existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "evidencias/t5-oled.png", "padrao": r"\S", "desc": "evidencias/t5-oled.png existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "evidencias/t5-nodered.png", "padrao": r"\S", "desc": "evidencias/t5-nodered.png existe e nao esta vazio"},
      {"tipo": "compila", "desc": "projeto compila"},
  ]},
  # T6 — arquivos: src/config.h src/main.c evidencias/t6-serial.txt evidencias/t6-comparacao.md README.md
  {"token": "T6", "nome": "NVS, diagnostico e comparacao", "pontos": 20, "checks": [
      # TODO: defina as verificacoes desta tarefa
      # ajuste o "padrao" (regex) de cada arquivo; r"\S" = existe e nao esta vazio
      {"tipo": "contem", "arquivo": "src/config.h", "padrao": r"\S", "desc": "src/config.h existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "src/main.c", "padrao": r"\S", "desc": "src/main.c existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "evidencias/t6-serial.txt", "padrao": r"\S", "desc": "evidencias/t6-serial.txt existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "evidencias/t6-comparacao.md", "padrao": r"\S", "desc": "evidencias/t6-comparacao.md existe e nao esta vazio"},
      {"tipo": "contem", "arquivo": "README.md", "padrao": r"\S", "desc": "README.md existe e nao esta vazio"},
      {"tipo": "compila", "desc": "projeto compila"},
  ]},
]
# =====================================================================


def sh(args, cwd=None):
    try:
        return subprocess.run(args, cwd=cwd, capture_output=True, text=True,
                              encoding="utf-8", errors="replace")
    except FileNotFoundError:
        class R:
            returncode = 127; stdout = ""; stderr = f"{args[0]} nao encontrado"
        return R()


def git(args):
    return sh(["git", "-C", REPO] + args)


def commits():
    out = git(["log", "--format=%H%x1f%s"]).stdout.strip("\n")
    res = []
    if out:
        for line in out.split("\n"):
            h, _, s = line.partition("\x1f")
            res.append((h, s))
    return res


ALL = commits()


def commit_da_tarefa(token):
    pat = re.compile(r"^\s*" + re.escape(token) + r"\b")
    for h, s in ALL:
        if pat.search(s):
            return h, s
    return None, None


def ler(arquivo, base):
    p = pathlib.Path(base) / arquivo
    try:
        return p.read_text(encoding="utf-8", errors="replace")
    except FileNotFoundError:
        return None


def roda_check(chk, base):
    t = chk["tipo"]
    if t == "contem":
        txt = ler(chk["arquivo"], base)
        return txt is not None and re.search(chk["padrao"], txt) is not None
    if t == "nao_contem":
        txt = ler(chk["arquivo"], base)
        return txt is not None and re.search(chk["padrao"], txt) is None
    if t == "compila":
        return sh(["pio", "run", "-d", base]).returncode == 0
    return False


def log(msg=""):
    """Progresso no stderr (o stdout fica so com o boletim)."""
    print(msg, file=sys.stderr, flush=True)


def main():
    linhas, total, total_max = [], 0.0, 0
    for tar in TAREFAS:
        total_max += tar["pontos"]
        log(f"{tar['token']} — {tar['nome']}")
        sha, subj = commit_da_tarefa(tar["token"])
        if not sha:
            log(f"    sem commit iniciando com '{tar['token']}' -> 0 / {tar['pontos']}")
            linhas.append(f"| {tar['token']} — {tar['nome']} | :x: sem commit | 0 / {tar['pontos']} |")
            continue
        log(f"    commit {sha[:7]} \"{subj[:60]}\"")
        if not tar["checks"]:
            log(f"    sem checks definidos -> 0 / {tar['pontos']}")
            linhas.append(f"| {tar['token']} — {tar['nome']} | :warning: sem checks definidos | 0 / {tar['pontos']} |")
            continue
        tmp = tempfile.mkdtemp(prefix="wt-")
        add = git(["worktree", "add", "--detach", tmp, sha])
        if add.returncode != 0:
            log(f"    erro no checkout: {add.stderr.strip()[:120]} -> 0 / {tar['pontos']}")
            shutil.rmtree(tmp, ignore_errors=True)
            linhas.append(f"| {tar['token']} — {tar['nome']} | :x: erro no checkout | 0 / {tar['pontos']} |")
            continue
        try:
            n = len(tar["checks"]); passou = 0; detalhes = []
            for chk in tar["checks"]:
                if chk["tipo"] == "compila":
                    log("    ... compilando (pio run)")
                t0 = time.monotonic()
                ok = roda_check(chk, tmp)
                dt = time.monotonic() - t0
                passou += 1 if ok else 0
                detalhes.append(("[x] " if ok else "[ ] ") + chk["desc"])
                log(f"    {'[x]' if ok else '[ ]'} {chk['desc']}" + (f"  ({dt:.0f}s)" if dt >= 1 else ""))
            pts = round(tar["pontos"] * passou / n, 2)
            total += pts
            estado = "OK" if passou == n else ("PARCIAL" if passou else "FALHOU")
            log(f"    -> {estado}  {pts} / {tar['pontos']}")
            linhas.append(f"| {tar['token']} — {tar['nome']} | **{estado}** `{sha[:7]}` \"{subj[:32].replace('|', '/')}\" | {pts} / {tar['pontos']} |")
            linhas.append(f"| | {' · '.join(detalhes)} | |")
        finally:
            git(["worktree", "remove", "--force", tmp])
            shutil.rmtree(tmp, ignore_errors=True)

    nota = round(10 * total / total_max, 2) if total_max else 0
    md = "\n".join(
        [f"# Boletim — {GROUP}", "",
         f"**Nota: {nota} / 10**  ({total} de {total_max} pontos)", "",
         "| Tarefa | Situacao | Pontos |", "|---|---|---|"] + linhas) + "\n"

    print(md)
    pathlib.Path("GRADE.md").write_text(md, encoding="utf-8")
    pathlib.Path("nota.csv").write_text(f"{GROUP},{nota},{total},{total_max}\n", encoding="utf-8")

    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(md)
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as f:
            f.write(f"nota={nota}\n")


if __name__ == "__main__":
    main()
