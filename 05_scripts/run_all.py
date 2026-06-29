from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import subprocess
import sys
from pathlib import Path

import pandas as pd

VERSION = "v1.0.0"
EXCLUDED_MUNI = "510183"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def log(line: str, lines: list[str]) -> None:
    print(line, flush=True)
    lines.append(line)


def require(rows: list[dict[str, object]], name: str, observed: object, expected: object) -> None:
    passed = observed == expected
    rows.append({"assertion": name, "observed": observed, "expected": expected, "passed": passed})
    if not passed:
        raise AssertionError(f"{name}: observed={observed!r}, expected={expected!r}")


def read_csv_any(path: Path, **kwargs) -> pd.DataFrame:
    return pd.read_csv(path, **kwargs)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--skip-figures", action="store_true")
    args = parser.parse_args()
    root = args.root.resolve()
    lines: list[str] = []
    assertions: list[dict[str, object]] = []
    log(f"[START] repository root={root}", lines)

    panel_path = root / "04_reproduction_data/brazil_ltan_integrated_municipality_month_panel_2007_2021_repaired5570.csv.gz"
    modis_path = root / "04_reproduction_data/modis_municipality_month_2007_2021_repaired5570.csv.gz"
    coords_path = root / "04_reproduction_data/brazil_municipality_coordinates_preliminary_repaired5570.csv"
    pop_path = root / "04_reproduction_data/ibge_municipality_population_denominators_2007_2021_repaired5570.csv"
    fixed_path = root / "03_results_tables/v037/strong_history_baseline/strong_history_fixed_holdout_models_v037.csv"
    assert panel_path.exists(), f"Missing {panel_path}"
    assert modis_path.exists(), f"Missing {modis_path}"
    assert coords_path.exists(), f"Missing {coords_path}"
    assert pop_path.exists(), f"Missing {pop_path}"

    log("[CHECK] reading analytic panel", lines)
    panel = read_csv_any(panel_path, dtype={"res_muni": "string"})
    panel["res_muni"] = panel["res_muni"].astype("string").str.zfill(6)
    require(assertions, "panel rows", len(panel), 1002600)
    require(assertions, "panel municipalities", int(panel["res_muni"].nunique()), 5570)
    require(assertions, "panel total cases", int(panel["cases"].sum()), 302884)
    require(assertions, "excluded municipality 510183 present in panel", bool((panel["res_muni"] == EXCLUDED_MUNI).any()), False)

    log("[CHECK] reading MODIS derived panel", lines)
    modis = read_csv_any(modis_path, dtype={"res_muni": "string"})
    modis["res_muni"] = modis["res_muni"].astype("string").str.zfill(6)
    require(assertions, "MODIS rows", len(modis), 1002600)
    require(assertions, "MODIS municipalities", int(modis["res_muni"].nunique()), 5570)
    require(assertions, "excluded municipality 510183 present in MODIS panel", bool((modis["res_muni"] == EXCLUDED_MUNI).any()), False)

    log("[CHECK] reading coordinate and population files", lines)
    coords = read_csv_any(coords_path, dtype={"res_muni": "string"})
    possible_muni_cols = [c for c in coords.columns if "muni" in c.lower() or "code" in c.lower()]
    require(assertions, "coordinate rows", len(coords), 5570)
    if possible_muni_cols:
        col = possible_muni_cols[0]
        require(assertions, f"excluded municipality 510183 present in coordinates column {col}", bool(coords[col].astype("string").str.contains(EXCLUDED_MUNI, na=False).any()), False)
    pop = read_csv_any(pop_path, dtype={"res_muni": "string"})
    require(assertions, "population file rows", len(pop), 83550)
    require(assertions, "population file municipalities", int(pop["res_muni"].astype("string").str.zfill(6).nunique()), 5570)

    log("[CHECK] reading model performance table", lines)
    fixed = read_csv_any(fixed_path)
    vi_hist = fixed[(fixed["sample"] == "VI_only") & (fixed["outcome"] == "cases") & (fixed["model"] == "history_baseline")].iloc[0]
    vi_clim = fixed[(fixed["sample"] == "VI_only") & (fixed["outcome"] == "cases") & (fixed["model"] == "history_plus_climate_lag0_6")].iloc[0]
    vilst_hist = fixed[(fixed["sample"] == "VI_plus_LST") & (fixed["outcome"] == "cases") & (fixed["model"] == "history_baseline")].iloc[0]
    require(assertions, "VI-only fixed holdout observed total cases", int(vi_hist["test_observed"]), 51001)
    require(assertions, "VI-only history RMSE rounded", round(float(vi_hist["test_rmse"]), 3), 0.821)
    require(assertions, "VI-only climate RMSE rounded", round(float(vi_clim["test_rmse"]), 3), 0.807)
    require(assertions, "VI+LST fixed holdout observed total cases", int(vilst_hist["test_observed"]), 29757)
    require(assertions, "VI+LST history RMSE rounded", round(float(vilst_hist["test_rmse"]), 3), 0.748)

    out_assert = root / "03_results_tables/reproduced_data_integrity_assertions.csv"
    pd.DataFrame(assertions).to_csv(out_assert, index=False)
    log(f"[WRITE] {out_assert.relative_to(root)}", lines)

    if not args.skip_figures:
        log("[FIGURES] regenerating deterministic no-grid figures", lines)
        subprocess.run([sys.executable, str(root / "05_scripts/generate_figures.py"), "--root", str(root)], check=True)

    # update package manifest and checksums after regeneration
    manifest = root / "PACKAGE_FILE_MANIFEST.csv"
    checksum_file = root / "checksums_sha256.txt"
    rows = []
    checksum_lines = []
    for path in sorted(root.rglob("*")):
        if path.is_file() and path.name not in {"PACKAGE_FILE_MANIFEST.csv", "checksums_sha256.txt"}:
            rel = path.relative_to(root).as_posix()
            rows.append({"RelativePath": rel, "SizeBytes": path.stat().st_size})
            checksum_lines.append(f"{sha256(path)}  {rel}")
    with manifest.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["RelativePath", "SizeBytes"])
        writer.writeheader(); writer.writerows(rows)
    checksum_file.write_text("\n".join(checksum_lines) + "\n", encoding="utf-8")
    log("[WRITE] PACKAGE_FILE_MANIFEST.csv", lines)
    log("[WRITE] checksums_sha256.txt", lines)

    log("[DONE] repository checks completed", lines)
    (root / f"RUN_ALL_LOG_{VERSION}.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
