"""Salvar no GitHub / baixar atualização — funciona no Mac e no Windows.

  python3 ferramentas/sincronizar.py salvar ["mensagem opcional"]
  python3 ferramentas/sincronizar.py atualizar

salvar:    guarda tudo o que mudou (commit) e envia para o GitHub (push). Antes, puxa o que houver de novo.
atualizar: guarda o que mudou neste computador, baixa a versão nova do GitHub e reinstala o que for preciso.
Nunca apaga trabalho: em conflito, para e avisa.
"""
import datetime, os, subprocess, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def git(*a, ok=False):
    r = subprocess.run(["git", *a], cwd=RAIZ, text=True, capture_output=True)
    if r.returncode != 0 and not ok:
        print((r.stdout + r.stderr).strip())
        sys.exit(f"ERRO no git {' '.join(a)}")
    return r


def tem_mudanca():
    return bool(git("status", "--porcelain").stdout.strip())


def commit(msg):
    git("add", "-A")
    if tem_mudanca():
        quem = git("config", "user.name", ok=True).stdout.strip() or "Edinaldo"
        git("commit", "-m", msg or f"{quem}: salvo em {datetime.datetime.now():%d/%m/%Y %H:%M}")
        return True
    return False


def puxar():
    antes = git("rev-parse", "HEAD").stdout.strip()
    ramo = git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    if not git("ls-remote", "--heads", "origin", ramo, ok=True).stdout.strip():
        return antes, antes  # GitHub ainda vazio: nada para baixar
    r = git("pull", "--rebase", "--autostash", ok=True)
    if r.returncode != 0:
        git("rebase", "--abort", ok=True)
        print((r.stdout + r.stderr).strip())
        sys.exit("CONFLITO: a mesma coisa foi mudada aqui e no GitHub. Nada foi perdido; chame o Edimar.")
    depois = git("rev-parse", "HEAD").stdout.strip()
    return antes, depois


acao = sys.argv[1] if len(sys.argv) > 1 else ""
if acao == "salvar":
    salvou = commit(sys.argv[2] if len(sys.argv) > 2 else "")
    puxar()
    git("push", "-u", "origin", "HEAD")
    print("SALVO no GitHub." if salvou else "Nada novo para salvar; GitHub já está em dia.")
elif acao == "atualizar":
    commit("")  # guarda o trabalho local antes de baixar
    antes, depois = puxar()
    if antes == depois:
        print("JÁ ATUALIZADO: não havia nada novo no GitHub.")
    else:
        novidades = git("log", "--format=- %s", f"{antes}..{depois}").stdout.strip()
        mudou = git("diff", "--name-only", antes, depois).stdout
        if "animacao-3d/package" in mudou or not os.path.isdir(os.path.join(RAIZ, "animacao-3d", "node_modules")):
            subprocess.run(["npm", "install", "--no-audit", "--no-fund", "--silent"], cwd=os.path.join(RAIZ, "animacao-3d"), shell=os.name == "nt")
        print("ATUALIZADO. Novidades:\n" + novidades)
    git("push", ok=True)  # envia o que ele tinha salvo localmente
else:
    sys.exit("Use: salvar | atualizar")
