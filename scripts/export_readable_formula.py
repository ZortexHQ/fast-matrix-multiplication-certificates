#!/usr/bin/env python3
"""Render all terms of a committed JSON certificate as a readable exact formula."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path


def factor(row, letter, width):
    terms = []
    for index, value in enumerate(row):
        if value == 0:
            continue
        i, j = divmod(index, width)
        variable = f"{letter}{i+1}_{j+1}"
        if value == 1:
            terms.append("+ " + variable)
        elif value == -1:
            terms.append("- " + variable)
        else:
            raise ValueError("Readable example exporter accepts ternary certificates only")
    result = " ".join(terms) or "0"
    return result[2:] if result.startswith("+ ") else result


def render(path):
    raw = gzip.decompress(path.read_bytes()) if path.suffix == ".gz" else path.read_bytes()
    data = json.loads(raw)
    m, n, p = data["n"]
    rank = len(data["u"])
    lines = [
        f"# The complete {m} × {n} × {p}, {rank}-product formula", "",
        "[Proof and notation](../PROOF.md) · [Worked examples](../examples/README.md) · [Verification](../VERIFY.md)", "",
        f"This is a readable rendering of every term in [`{path.name}`](../../schemes_all_438/{path.name}).",
        "It is generated from the certificate; no terms are omitted. Indices below are one-based.", "",
        "Let `a(i,k)`, `b(k,j)` and `c(j,i)` be independent variables. The sum of the following",
        f"{rank} three-factor expressions equals `sum(i=1..{m}, k=1..{n}, j=1..{p}) a(i,k)*b(k,j)*c(j,i)`.",
        "The first two factors define a scalar multiplication; the third lists its signed output coefficients.",
        "The `c` variables express the tensor identity and are not additional runtime multiplications.", "",
        "For example, `a2_3` means `a(2,3)`. Expand the sum and compare coefficients to prove the identity;",
        "the linked verifier performs this comparison exactly.", "",
        "```text",
    ]
    for i, (u, v, w) in enumerate(zip(data["u"], data["v"], data["w"]), 1):
        lines.append(f"{i:03d}: ({factor(u, 'a', n)}) * ({factor(v, 'b', p)}) * ({factor(w, 'c', m)})")
    lines += ["```", "", "## Source identity", "", f"Decompressed JSON SHA-256: `{hashlib.sha256(raw).hexdigest()}`.", "",
              "Regenerate from the repository root:", "", "```bash",
              f"python3 scripts/export_readable_formula.py schemes_all_438/{path.name} --output docs/formulas/{m}x{n}x{p}.md", "```", ""]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(render(args.certificate))


if __name__ == "__main__":
    main()
