#!/usr/bin/env python3
"""Comprueba los enlaces relativos entre ficheros .md de los manuales de usuario.

Para cada enlace `[texto](ruta.md#ancla)` de los manuales indicados (por defecto,
profesor/ y directorPrograma/) verifica que el fichero existe y, si lleva ancla,
que el ancla corresponde a un título (#, ##, ###...) de ese fichero según las
reglas de GitHub: minúsculas, se quitan signos de puntuación y emojis, espacios a
guiones, se conservan letras acentuadas y ñ; títulos repetidos llevan -1, -2...

Uso: python3 docs/scripts/verificar_enlaces_manual.py [manual ...]
Sale con código 1 si hay algún enlace o ancla rotos, o si un manual indicado no existe.
"""
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1] / 'MANUAL_USUARIO'
ENLACE = re.compile(r'(?<!!)\[((?:[^\[\]]|\[[^\]]*\])*)\]\(([^)\s]+)\)')
TITULO = re.compile(r'^(#{1,6})\s+(.*?)\s*#*\s*$')


def slug(titulo):
    t = titulo.strip().lower()
    # U+FE0F (selector de variación de los emojis) es de categoría M, pero
    # GitHub lo quita: se descarta aparte.
    t = ''.join(
        c for c in t
        if c in ' -_' or (unicodedata.category(c)[0] in 'LNM' and c != '\ufe0f')
    )
    return t.replace(' ', '-')


def anclas(fichero):
    vistos = Counter()
    resultado = set()
    en_codigo = False
    for linea in fichero.read_text(encoding='utf-8').splitlines():
        if linea.startswith('```'):
            en_codigo = not en_codigo
            continue
        m = None if en_codigo else TITULO.match(linea)
        if m:
            base = slug(m.group(2))
            ancla = base if vistos[base] == 0 else f'{base}-{vistos[base]}'
            vistos[base] += 1
            resultado.add(ancla)
    return resultado


def main(manuales):
    rotos = 0
    total = 0
    for manual in manuales:
        if not (RAIZ / manual).is_dir():
            print(f'manual inexistente: {manual}')
            rotos += 1
            continue
        for fichero in sorted((RAIZ / manual).glob('*.md')):
            for n, linea in enumerate(fichero.read_text(encoding='utf-8').splitlines(), 1):
                for m in ENLACE.finditer(linea):
                    destino = m.group(2)
                    if destino.startswith(('http:', 'https:', 'mailto:', '/')):
                        continue
                    ruta, _, ancla = destino.partition('#')
                    if ruta and not ruta.endswith('.md'):
                        continue
                    total += 1
                    objetivo = (fichero.parent / ruta).resolve() if ruta else fichero
                    rel = fichero.relative_to(RAIZ)
                    if not objetivo.exists():
                        print(f'{rel}:{n}: fichero inexistente: {destino}')
                        rotos += 1
                    elif ancla and ancla not in anclas(objetivo):
                        print(f'{rel}:{n}: ancla inexistente: {destino}')
                        rotos += 1
    print(f'{total} enlaces a .md comprobados, {rotos} rotos.')
    return 1 if rotos else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:] or ['profesor', 'directorPrograma']))
