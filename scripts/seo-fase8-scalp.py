"""SEO fase 8 (09-12-2026): contenido ampliado (intro, usos, pasos, datos, FAQ)
para 50 fichas Scalp, sacado de su PDF en public/fichas/. El contenido está en
scripts/seo-fase8-scalp.json.

Sin reclamos biocidas, sanitarios ni de contacto con alimentos ni amianto.
Fuera a propósito: Anti-M, Batinet 3100 y Scalpfuge Antimousse (son biocidas),
DMC 73 (el PDF se contradice: «para calizos» pero «ataca piedras y mármoles»,
pH 14 con ácido fluorhídrico), Aqua 04 (lejía y contacto con alimentos) y
Scalpfuge Acryl (su PDF es el de otro producto).

Corrige además el texto corto de Despega Papel (estaba copiado del de Despega
Moquetas) y el de Scalpfuge 32 (copiado del de Scalpfuge Color).

Uso: python3 -I scripts/seo-fase8-scalp.py src/data/fichas-ampliadas.json src/data/products.json
Falla si alguna ficha ya está ampliada (no se pisa nada).
"""
import json, os, sys

NEW = json.load(open(os.path.join(os.path.dirname(__file__), "seo-fase8-scalp.json"), encoding="utf-8"))
SHORT = {
    "scalp-despega-papel": "Concentrado para quitar papel pintado normal o vinílico. Se diluye en agua (50-100 ml en 5 L), actúa en 10-30 minutos y el papel sale con espátula. Olor suave, sin COV.",
    "scalpfuge-32": "Producto de inyección contra la humedad que sube por capilaridad en los muros. Se inyecta a baja presión en taladros en la base de la pared. Incoloro, sin olor, apto en lugares habitados.",
}

amp_path, prod_path = sys.argv[1], sys.argv[2]
amp = json.load(open(amp_path, encoding="utf-8"))
for s, v in NEW.items():
    assert s not in amp, f"{s} ya está ampliada"
    amp[s] = v
open(amp_path, "w", encoding="utf-8").write(json.dumps(amp, ensure_ascii=False, indent=2) + "\n")

prod = json.load(open(prod_path, encoding="utf-8"))
by = {p["slug"]: p for p in prod}
for s, t in SHORT.items():
    by[s]["short"] = t
open(prod_path, "w", encoding="utf-8").write(json.dumps(prod, ensure_ascii=False, indent=2) + "\n")
print(f"{len(NEW)} fichas ampliadas, {len(SHORT)} textos cortos corregidos")
