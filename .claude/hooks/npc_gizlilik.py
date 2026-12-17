#!/usr/bin/env python3
"""MURIM NPC gizlilik kontrolu (PreToolUse hook).

- Ana ajan (GM) ve npc/npc-yaratici disindaki her ajan: npc/ klasorunu
  okuyamaz, yazamaz, icinde arama yapamaz.
- npc ajani: yalnizca kurallar/npc_kurallari.md, npc/<id>/ ve
  oyun/npc_kamu/<id>.md (salt okunur) dosyalarina erisir.
- npc-yaratici: kurallar/ ve oyun/npc_kamu/ dosyalarini okur (senaryo kartini
  okumaz; NPC'ler oyuncuyu "oyuncu" olarak bilmez);
  yalnizca npc/<id>/ ve oyun/npc_kamu/<id>.md dosyalarina yazar.
- Her ajan ornegi, ilk dokundugu NPC kimligine baglanir; baska bir NPC'nin
  dosyasina erisemez.
"""
import json
import os
import re
import sys

NPC_ROLLERI = ("npc", "npc-yaratici")
OKUMA = {"Read", "Grep", "Glob"}
YAZMA = {"Write", "Edit", "MultiEdit", "NotebookEdit"}


def reddet(sebep):
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": sebep,
        }
    }, ensure_ascii=False))
    sys.exit(0)


def goreli(yol, cwd, kok):
    if not yol:
        yol = cwd
    tam = os.path.realpath(os.path.join(cwd, os.path.expanduser(yol)))
    try:
        r = os.path.relpath(tam, kok)
    except ValueError:
        return None
    if r == os.curdir:
        return ""
    if r.startswith(os.pardir):
        return None
    return r.replace(os.sep, "/")


def npc_kimligi(r):
    """Yolun ait oldugu NPC kimligi (npc/<id>/... veya oyun/npc_kamu/<id>.md)."""
    if r is None:
        return None
    p = r.split("/")
    if len(p) >= 2 and p[0] == "npc" and p[1]:
        return p[1]
    if len(p) == 3 and p[0] == "oyun" and p[1] == "npc_kamu" and p[2].endswith(".md"):
        return p[2][:-3]
    return None


def npc_kapsar(r):
    """Yol npc/ klasorunu veya icini kapsiyor mu (arama icin)."""
    return r is not None and (r in ("", "npc") or r.startswith("npc/"))


def bagla(kok, ajan_id, kimlik):
    d = os.path.join(kok, ".claude", "hooks", ".baglar")
    os.makedirs(d, exist_ok=True)
    f = os.path.join(d, re.sub(r"[^A-Za-z0-9_.-]", "_", ajan_id))
    if os.path.exists(f):
        with open(f) as h:
            bagli = h.read().strip()
        if bagli != kimlik:
            reddet(f"Bu ajan '{bagli}' kimligine bagli; '{kimlik}' dosyalarina erisemez.")
    else:
        with open(f, "w") as h:
            h.write(kimlik)


def main():
    try:
        veri = json.load(sys.stdin)
    except Exception:
        sys.exit(0)
    arac = veri.get("tool_name", "")
    girdi = veri.get("tool_input") or {}
    cwd = veri.get("cwd") or os.getcwd()
    kok = os.path.realpath(os.environ.get("CLAUDE_PROJECT_DIR") or cwd)
    ajan_id = veri.get("agent_id")
    rol = veri.get("agent_type") if ajan_id else None

    yol_alani = girdi.get("file_path") or girdi.get("notebook_path")
    if arac in ("Grep", "Glob"):
        yol_alani = girdi.get("path")
    r = goreli(yol_alani, cwd, kok) if (yol_alani or arac in ("Grep", "Glob")) else None

    if rol in NPC_ROLLERI:
        if arac == "Bash":
            reddet("NPC ajanlari kabuk komutu kullanamaz.")
        if arac not in OKUMA | YAZMA:
            sys.exit(0)
        if r is None:
            reddet("NPC ajanlari proje disina erisemez.")
        kimlik = npc_kimligi(r)

        if rol == "npc":
            if arac in ("Grep", "Glob"):
                reddet("npc ajani arama yapamaz; yalnizca kendi dosyalarini okur.")
            if r == "kurallar/npc_kurallari.md" and arac in OKUMA:
                sys.exit(0)
            if kimlik is None:
                reddet("npc ajani yalnizca kurallar/npc_kurallari.md, npc/<id>/ ve oyun/npc_kamu/<id>.md dosyalarina erisir.")
            if r.startswith("oyun/") and arac in YAZMA:
                reddet("Kamu kartini (beden, alem) GM tutar; npc ajani degistiremez.")
            bagla(kok, ajan_id, kimlik)
            sys.exit(0)

        # npc-yaratici
        if arac in OKUMA:
            if arac in ("Grep", "Glob") and npc_kapsar(r):
                reddet("npc-yaratici baska NPC'lerin gizli klasorlerinde arama yapamaz.")
            if r.startswith("kurallar/") or r == "kurallar" \
                    or r == "oyun/npc_kamu" or r.startswith("oyun/npc_kamu/"):
                sys.exit(0)
            if r.startswith("npc/") and kimlik:
                bagla(kok, ajan_id, kimlik)
                sys.exit(0)
            reddet("npc-yaratici yalnizca kurallar/, oyun/npc_kamu/ ve kendi npc/<id>/ klasorunu okur.")
        # yazma
        if kimlik is None:
            reddet("npc-yaratici yalnizca npc/<id>/ ve oyun/npc_kamu/<id>.md dosyalarina yazar.")
        bagla(kok, ajan_id, kimlik)
        sys.exit(0)

    # Ana ajan (GM) veya baska bir ajan
    if arac == "Bash":
        komut = girdi.get("command", "")
        if re.search(r"(?<![\w.-])npc(?![\w.-])", komut):
            reddet("GM npc/ klasorune erisemez. NPC ile ancak npc ajani uzerinden konusulur.")
        sys.exit(0)
    if arac in ("Grep",) and npc_kapsar(r):
        reddet("Arama npc/ klasorunu kapsiyor. path olarak kurallar/ veya oyun/ ver.")
    if arac in OKUMA | YAZMA and arac != "Glob" and r is not None and (r == "npc" or r.startswith("npc/")):
        reddet("GM npc/ klasorunu okuyamaz ve yazamaz. NPC ile ancak npc ajani uzerinden konusulur.")
    sys.exit(0)


if __name__ == "__main__":
    main()
