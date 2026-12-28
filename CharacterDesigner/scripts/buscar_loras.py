#!/usr/bin/env python3
"""Busca LoRAs SFW no Civitai e imprime metadados em JSON. Não baixa nada."""
import argparse, json, os, urllib.parse, urllib.request

def resumir(dados):
    out = []
    for m in dados.get("items", []):
        for v in m["modelVersions"]:
            if v.get("baseModel") != resumir.base:
                continue
            f = next((f for f in v.get("files", []) if f.get("name", "").endswith(".safetensors")), None)
            if not f:
                continue
            out.append({
                "nome": m.get("name"), "versao": v.get("name"), "base": v.get("baseModel"),
                "pagina": f"https://civitai.com/models/{m['id']}?modelVersionId={v['id']}",
                "download": f.get("downloadUrl"), "arquivo": f.get("name"),
                "mb": round(f.get("sizeKB", 0) / 1024, 1),
                "triggers": v.get("trainedWords", []),
                "stats": m.get("stats", {}),
                "scan_virus": f.get("virusScanResult"), "scan_pickle": f.get("pickleScanResult"),
                "uso_comercial": m.get("allowCommercialUse"), "exige_credito": not m.get("allowNoCredit", False),
                "exemplos": [i.get("url") for i in v.get("images", [])[:3]],
            })
            break
    return out

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--base", required=True)
    p.add_argument("--termo"); p.add_argument("--tag")
    p.add_argument("--limite", type=int, default=20)
    a = p.parse_args()
    q = {"types": "LORA", "baseModels": a.base, "limit": a.limite}
    if a.termo: q["query"] = a.termo
    if a.tag: q["tag"] = a.tag
    headers = {"User-Agent": "criar-personagem-anime"}
    if os.getenv("CIVITAI_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["CIVITAI_TOKEN"]
    req = urllib.request.Request("https://civitai.com/api/v1/models?" + urllib.parse.urlencode(q), headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            dados = json.load(r)
    except Exception as e:
        raise SystemExit(f"Falha na busca ({e}). Use busca web.")
    resumir.base = a.base
    print(json.dumps(resumir(dados), indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
