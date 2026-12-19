#!/usr/bin/env python3
"""Auditor frontend exprés: dominios -> problemas vendibles.
Uso: python3 auditor.py ejemplo.com otro.es
Solo lectura pública: HTML, cabeceras y tiempos. No ataca ni escanea puertos.
"""
import argparse, json, re, sys, time, ssl, urllib.request, urllib.error
from html.parser import HTMLParser

class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.imgs=[]; self.links=[]; self.scripts=0; self.title=""; self.lang=None; self.meta={}; self.h1=0; self._t=False
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=="html": self.lang=a.get("lang")
        if tag=="title": self._t=True
        if tag=="h1": self.h1+=1
        if tag=="img": self.imgs.append(a)
        if tag=="script": self.scripts+=1
        if tag=="meta" and a.get("name"): self.meta[a["name"].lower()]=a.get("content","")
        if tag=="a": self.links.append(a)
    def handle_endtag(self, tag):
        if tag=="title": self._t=False
    def handle_data(self, d):
        if self._t: self.title+=d.strip()

def audit(domain):
    url=domain if domain.startswith("http") else "https://"+domain
    req=urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0 AuditorFrontend/0.1"})
    t0=time.time(); issues=[]; score=100
    try:
        with urllib.request.urlopen(req, timeout=15, context=ssl.create_default_context()) as r:
            body=r.read(2_000_000); headers={k.lower():v for k,v in r.headers.items()}; final=r.geturl(); status=r.status
    except Exception as e:
        return domain, 0, [f"No responde o bloquea lectura pública: {e}"]
    elapsed=time.time()-t0; html=body.decode("utf-8","ignore"); p=P(); p.feed(html)
    def add(points,msg):
        nonlocal score; score-=points; issues.append(msg)
    if elapsed>2.5: add(15,f"Lento: primera respuesta+descarga {elapsed:.1f}s")
    elif elapsed>1.2: add(7,f"Mejorable: respuesta {elapsed:.1f}s")
    if len(body)>800_000: add(10,f"HTML pesado: {len(body)//1024} KB solo documento")
    if p.scripts>25: add(10,f"Muchos scripts en HTML: {p.scripts}")
    noalt=[i for i in p.imgs if not i.get("alt")]
    if noalt: add(min(15,3*len(noalt)),f"Accesibilidad: {len(noalt)}/{len(p.imgs)} imágenes sin alt")
    if not p.lang: add(8,"Accesibilidad/SEO: falta lang en <html>")
    if not p.title: add(10,"SEO: falta <title>")
    if "description" not in p.meta: add(8,"SEO: falta meta description")
    if "viewport" not in p.meta: add(10,"Móvil: falta meta viewport")
    if p.h1!=1: add(5,f"Estructura: {p.h1} H1 (ideal 1)")
    for h,label in [("strict-transport-security","HSTS"),("content-security-policy","CSP"),("x-content-type-options","X-Content-Type-Options"),("referrer-policy","Referrer-Policy")]:
        if h not in headers: add(4,f"Seguridad: falta cabecera {label}")
    if "angular" in html.lower() or "ng-version" in html.lower(): issues.append("Stack detectado: Angular")
    if "react" in html.lower() or "__next" in html.lower(): issues.append("Stack detectado: React/Next")
    if "vue" in html.lower() or "__nuxt" in html.lower(): issues.append("Stack detectado: Vue/Nuxt")
    if final.startswith("http://"): add(15,"Sin HTTPS en URL final")
    return final, max(0,score), issues or ["Sin problemas evidentes en lectura pública"]

if __name__=="__main__":
    ap=argparse.ArgumentParser(description="Auditor frontend exprés")
    ap.add_argument("domains", nargs="*", help="Dominios a auditar")
    ap.add_argument("--file", help="Archivo con un dominio por línea")
    ap.add_argument("--json", action="store_true", help="Salida JSON")
    a=ap.parse_args(); domains=list(a.domains)
    if a.file:
        domains += [l.strip() for l in open(a.file,encoding="utf-8") if l.strip() and not l.startswith("#")]
    results=[]
    for d in domains:
        url,score,issues=audit(d)
        results.append({"url":url,"salud":score,"oportunidad":100-score,"problemas":issues})
    results.sort(key=lambda r:-r["oportunidad"])
    if a.json:
        print(json.dumps(results,ensure_ascii=False,indent=2))
    else:
        for r in results:
            print(f"\n{r['url']} — puntuación oportunidad {r['oportunidad']}/100 (salud {r['salud']}/100)")
            for i in r["problemas"]: print(" -",i)
