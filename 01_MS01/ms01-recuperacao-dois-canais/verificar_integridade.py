"""Leia SHA256SUMS e confira a árvore, exceto a pasta .git da raiz. Python 3.12."""
from hashlib import sha256
from pathlib import Path
import re
import sys

def digest(p):
    return sha256(p.read_bytes()).hexdigest()

def check(root):
    manifest = root / "SHA256SUMS"
    expected = {}
    for line in manifest.read_text(encoding="utf-8").splitlines():
        match = re.fullmatch(r"([a-f0-9]{64})  ([A-Za-z0-9_./-]+)", line)
        if not match:
            raise ValueError("Linha de manifesto inválida")
        key = match[2]
        if key in expected or key == manifest.name or any(
                part in ("", ".", "..", ".git") for part in key.split("/")):
            raise ValueError("Nome de arquivo inválido ou repetido")
        expected[key] = match[1]
    actual = {}
    def visit(folder):
        for item in folder.iterdir():
            if item.is_symlink() or item.is_junction():
                raise ValueError(f"Vínculo inesperado em {item.name}")
            if folder == root and item.name == ".git" and item.is_dir():
                continue
            if item.is_dir():
                visit(item)
            elif not item.is_file():
                raise ValueError(f"Entrada especial em {item.name}")
            elif item != manifest:
                actual[item.relative_to(root).as_posix()] = digest(item)
    visit(root)
    errors = sorted(name for name in set(expected) | set(actual)
                    if actual.get(name) != expected.get(name))
    if errors or not expected:
        raise ValueError("Arquivos ausentes, extras ou alterados " + repr(errors))
    print(f"{root.name} | {len(actual)} arquivos conferidos | SHA256SUMS {digest(manifest)}")

if __name__ == "__main__":
    if not sys.flags.isolated:
        sys.exit("Use python -I -B -X utf8 verificar_integridade.py")
    here = Path(__file__).resolve().parent
    check(here)
    if (here / "MS01-RC2").is_dir():
        check(here / "MS01-RC2")
        check(here / "MS01-RC2" / "computacional")

    check(here / "MS01-v1.0.0")
    check(here / "MS01-v1.0.0" / "computacional")
