"""Reporte reproducible de Issues y PR de NovaDesk usando gh CLI.

Se ejecuta en GitHub Actions; no utiliza IA ni API de pago.
El resultado refleja Issues/PR del repositorio, NO campos personalizados de Projects.
"""

from __future__ import annotations

import json
import os
import subprocess
from datetime import datetime, timezone
from pathlib import Path


def gh_json(*args: str) -> list[dict]:
    cmd = ["gh", *args, "--repo", os.environ["GITHUB_REPOSITORY"]]
    completed = subprocess.run(cmd, text=True, capture_output=True, check=True)
    return json.loads(completed.stdout)


def clean(value: str) -> str:
    return " ".join(str(value).split()).replace("|", "\\|")


def main() -> None:
    repo = os.environ["GITHUB_REPOSITORY"]
    issues = gh_json(
        "issue", "list", "--state", "all", "--limit", "100",
        "--json", "number,title,state,labels,url"
    )
    merged_prs = gh_json(
        "pr", "list", "--state", "merged", "--limit", "10",
        "--json", "number,title,mergedAt,url"
    )
    abiertos = [i for i in issues if i["state"].upper() == "OPEN"]
    cerrados = [i for i in issues if i["state"].upper() == "CLOSED"]
    trabajando = [
        i for i in abiertos
        if any(label["name"] == "estado:en-desarrollo" for label in i.get("labels", []))
    ]
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        "# NovaDesk — Reporte de avance del backlog",
        "",
        f"**Repositorio:** `{repo}`  ",
        f"**Generado:** {now}",
        "",
        "## Indicadores basados en GitHub Issues",
        "",
        "| Indicador | Cantidad |",
        "|---|---:|",
        f"| Issues registradas (máximo 100 consultadas) | {len(issues)} |",
        f"| Issues abiertas | {len(abiertos)} |",
        f"| Issues cerradas | {len(cerrados)} |",
        f"| Issues abiertas en desarrollo (etiqueta) | {len(trabajando)} |",
        "",
        "## Issues abiertas",
        "",
        "| Número | Historia o tarea | Estado de seguimiento |",
        "|---|---|---|",
    ]
    for issue in sorted(abiertos, key=lambda i: i["number"]):
        labels = {l["name"] for l in issue.get("labels", [])}
        estado = "En desarrollo" if "estado:en-desarrollo" in labels else "Pendiente / sin etiqueta"
        lines.append(
            f"| [#{issue['number']}]({issue['url']}) | {clean(issue['title'])} | {estado} |"
        )
    if not abiertos:
        lines.append("| — | No hay Issues abiertas | — |")

    lines += [
        "",
        "## Últimos Pull Requests fusionados",
        "",
        "| PR | Cambio | Fecha de merge |",
        "|---|---|---|",
    ]
    for pr in sorted(merged_prs, key=lambda p: p.get("mergedAt") or "", reverse=True):
        date = (pr.get("mergedAt") or "")[:10] or "—"
        lines.append(f"| [#{pr['number']}]({pr['url']}) | {clean(pr['title'])} | {date} |")
    if not merged_prs:
        lines.append("| — | No hay PR fusionados | — |")

    lines += [
        "",
        "> **Alcance del reporte:** datos de Issues y PR en GitHub. "
        "No equivale a una lectura directa de los campos personalizados del tablero Projects, "
        "ni demuestra automáticamente progreso funcional sin pruebas y revisiones.",
        "",
    ]
    report = "\n".join(lines)
    Path("reporte-backlog.md").write_text(report, encoding="utf-8")
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as handle:
            handle.write(report)
    print(report)


if __name__ == "__main__":
    main()
