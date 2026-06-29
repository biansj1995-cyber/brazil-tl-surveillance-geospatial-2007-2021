from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

COLORS = {
    "blue": "#0077BB",
    "orange": "#EE7733",
    "green": "#009988",
    "red": "#CC3311",
    "magenta": "#EE3377",
    "grey": "#6B7280",
    "light_grey": "#D1D5DB",
}


def setup() -> None:
    plt.rcParams.update({
        "font.size": 9,
        "axes.titlesize": 11,
        "axes.labelsize": 9,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8,
        "legend.fontsize": 8,
        "axes.grid": False,
        "figure.dpi": 300,
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
    })


def panel_label(ax, label: str) -> None:
    ax.text(-0.08, 1.08, label, transform=ax.transAxes, fontsize=12, fontweight="bold", va="top")


def strip(ax) -> None:
    ax.grid(False)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def save(fig, out_base: Path) -> None:
    out_base.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_base.with_suffix(".png"))
    fig.savefig(out_base.with_suffix(".svg"))
    plt.close(fig)


def figure1(root: Path) -> None:
    df = pd.read_csv(root / "figures/source_data/figure1_national_trends_source_v037.csv")
    fig, axes = plt.subplots(2, 2, figsize=(7.6, 7.4), constrained_layout=True)
    years = df["event_year"]
    ax = axes[0, 0]
    ax.bar(years, df["cases"] / 1000, color=COLORS["blue"])
    ax.set_title("Notified cases")
    ax.set_ylabel("Cases, thousands")
    ax.set_xlim(2006.5, 2021.5)
    panel_label(ax, "A"); strip(ax)

    ax = axes[0, 1]
    ax.plot(years, df["incidence_per_100k"], marker="o", color=COLORS["orange"])
    ax.set_title("Incidence")
    ax.set_ylabel("Per 100,000")
    ax.set_xlim(2006.5, 2021.5)
    panel_label(ax, "B"); strip(ax)

    ax = axes[1, 0]
    ax.plot(years, df["lab_confirmation_pct"], marker="o", color=COLORS["green"])
    ax.set_title("Laboratory-confirmation proportion")
    ax.set_ylabel("%")
    ax.set_ylim(0, 100)
    ax.set_xlabel("Year")
    ax.set_xlim(2006.5, 2021.5)
    panel_label(ax, "C"); strip(ax)

    ax = axes[1, 1]
    ax.plot(years, df["mucosal_pct"], marker="o", color=COLORS["red"])
    ax.set_title("Mucosal-form proportion")
    ax.set_ylabel("%")
    ax.set_xlabel("Year")
    ax.set_xlim(2006.5, 2021.5)
    panel_label(ax, "D"); strip(ax)
    for ax in axes.ravel():
        ax.set_xticks([2007, 2010, 2013, 2016, 2019, 2021])
    fig.suptitle("National TL surveillance indicators, Brazil, 2007-2021", fontsize=13)
    save(fig, root / "figures/main/Figure_1_national_TL_surveillance_indicators_no_grid")


def figure2(root: Path) -> None:
    df = pd.read_csv(root / "figures/source_data/figure2_state_burden_confirmation_source_v037.csv")
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 8.2), constrained_layout=True)
    burden = df.sort_values("cases", ascending=True)
    ax = axes[0]
    ax.barh(burden["state_name"], burden["cases"] / 1000, color=COLORS["blue"])
    ax.set_title("State burden")
    ax.set_xlabel("Cases, thousands")
    panel_label(ax, "A"); strip(ax)

    confirm = df.sort_values("lab_confirmation_pct", ascending=True)
    colors = [COLORS["green"] if c >= 1000 else COLORS["light_grey"] for c in confirm["cases"]]
    ax = axes[1]
    ax.barh(confirm["state_name"], confirm["lab_confirmation_pct"], color=colors)
    national = df["lab_confirmed_cases"].sum() / df["confirmation_classifiable_cases"].sum() * 100
    ax.axvline(national, color=COLORS["red"], linestyle="--", linewidth=1, label="National")
    ax.set_title("Diagnostic confirmation")
    ax.set_xlabel("Laboratory-confirmation proportion, %")
    ax.set_xlim(0, 100)
    ax.legend(loc="lower right", frameon=True)
    panel_label(ax, "B"); strip(ax)
    fig.suptitle("State-level TL burden and laboratory confirmation, 2007-2021", fontsize=13)
    save(fig, root / "figures/main/Figure_2_state_TL_burden_lab_confirmation_no_grid")


def figure3(root: Path) -> None:
    df = pd.read_csv(root / "figures/source_data/figure3_strong_history_macroregion_calibration_source_v037.csv")
    df = df[df["split"].eq("fixed_2019_2021")].copy()
    order = ["North", "Northeast", "Central-West", "Southeast", "South"]
    model_labels = {
        "history_baseline": "History",
        "history_plus_climate_lag0_6": "History + climate",
        "history_plus_vi_lag0_6": "History + VI",
        "history_plus_climate_vi_lag0_6": "History + climate + VI",
        "history_plus_vi_lst_lag0_6": "History + VI+LST",
        "history_plus_climate_vi_lst_lag0_6": "History + climate + VI+LST",
    }
    color_map = {
        "history_baseline": COLORS["grey"],
        "history_plus_climate_lag0_6": COLORS["orange"],
        "history_plus_vi_lag0_6": COLORS["green"],
        "history_plus_climate_vi_lag0_6": COLORS["blue"],
        "history_plus_vi_lst_lag0_6": COLORS["magenta"],
        "history_plus_climate_vi_lst_lag0_6": COLORS["red"],
    }
    panels = [
        ("VI_only", "cases", "Total cases; VI-only sample", ["history_baseline", "history_plus_climate_lag0_6", "history_plus_vi_lag0_6", "history_plus_climate_vi_lag0_6"]),
        ("VI_plus_LST", "cases", "Total cases; VI+LST sample", ["history_baseline", "history_plus_climate_lag0_6", "history_plus_vi_lst_lag0_6", "history_plus_climate_vi_lst_lag0_6"]),
        ("VI_only", "lab_confirmed_cases", "Lab-confirmed cases; VI-only sample", ["history_baseline", "history_plus_climate_lag0_6", "history_plus_vi_lag0_6", "history_plus_climate_vi_lag0_6"]),
        ("VI_plus_LST", "lab_confirmed_cases", "Lab-confirmed cases; VI+LST sample", ["history_baseline", "history_plus_climate_lag0_6", "history_plus_vi_lst_lag0_6", "history_plus_climate_vi_lst_lag0_6"]),
    ]
    fig, axes = plt.subplots(2, 2, figsize=(8.6, 7.6), constrained_layout=True, sharey=True)
    handles = []
    labels = []
    for i, (ax, (sample, outcome, title, models)) in enumerate(zip(axes.ravel(), panels)):
        sub = df[(df["sample"].eq(sample)) & (df["outcome"].eq(outcome))]
        for m in models:
            cur = sub[sub["model"].eq(m)].set_index("macroregion").reindex(order)
            line, = ax.plot(order, cur["observed_expected_ratio"], marker="o", linewidth=1.6, color=color_map[m], label=model_labels[m])
            if model_labels[m] not in labels:
                handles.append(line); labels.append(model_labels[m])
        ax.axhline(1.0, color="black", linestyle=":", linewidth=1)
        ax.set_title(title)
        ax.tick_params(axis="x", rotation=45)
        if i in [0, 2]: ax.set_ylabel("Observed / predicted cases")
        if i in [2, 3]: ax.set_xlabel("Macroregion")
        panel_label(ax, "ABCD"[i]); strip(ax)
    fig.legend(handles, labels, loc="lower center", ncol=3, frameon=False, bbox_to_anchor=(0.5, -0.02))
    fig.suptitle("Sequential one-month-ahead holdout calibration by macroregion", fontsize=13)
    save(fig, root / "figures/main/Figure_3_strong_history_macroregion_calibration_no_grid")


def supplementary_s1(root: Path) -> None:
    df = pd.read_csv(root / "figures/source_data/supplementary_figure_s1_strong_history_rolling_origin_source_v037.csv")
    labels = {
        "history_plus_climate_lag0_6": "Climate",
        "history_plus_vi_lag0_6": "VI",
        "history_plus_climate_vi_lag0_6": "Climate + VI",
        "history_plus_vi_lst_lag0_6": "VI+LST",
        "history_plus_climate_vi_lst_lag0_6": "Climate + VI+LST",
    }
    colors = {
        "history_plus_climate_lag0_6": COLORS["orange"],
        "history_plus_vi_lag0_6": COLORS["green"],
        "history_plus_climate_vi_lag0_6": COLORS["blue"],
        "history_plus_vi_lst_lag0_6": COLORS["magenta"],
        "history_plus_climate_vi_lst_lag0_6": COLORS["red"],
    }
    panels = [
        ("VI_only", "cases", "Total cases; VI-only sample"),
        ("VI_plus_LST", "cases", "Total cases; VI+LST sample"),
        ("VI_only", "lab_confirmed_cases", "Lab-confirmed cases; VI-only sample"),
        ("VI_plus_LST", "lab_confirmed_cases", "Lab-confirmed cases; VI+LST sample"),
    ]
    fig, axes = plt.subplots(2, 2, figsize=(8.6, 7.6), constrained_layout=True)
    handles, leg_labels = [], []
    for ax, (sample, outcome, title) in zip(axes.ravel(), panels):
        sub = df[df["sample"].eq(sample) & df["outcome"].eq(outcome)]
        for model, cur in sub.groupby("model"):
            cur = cur.sort_values("test_year")
            line, = ax.plot(cur["test_year"], cur["test_rmse_minus_history"], marker="o", linewidth=1.5, color=colors.get(model, COLORS["grey"]), label=labels.get(model, model))
            if labels.get(model, model) not in leg_labels:
                handles.append(line); leg_labels.append(labels.get(model, model))
        ax.axhline(0, color="black", linestyle=":", linewidth=1)
        ax.set_title(title)
        ax.set_ylabel("RMSE delta vs history")
        ax.set_xticks([2017, 2018, 2019, 2020, 2021])
        if ax in axes[1, :]: ax.set_xlabel("Test year")
        strip(ax)
    fig.legend(handles, leg_labels, loc="lower center", ncol=3, frameon=False, bbox_to_anchor=(0.5, -0.02))
    fig.suptitle("Rolling-origin deltas versus the strong history baseline", fontsize=13)
    save(fig, root / "figures/supplementary/Supplementary_Figure_S1_strong_history_rolling_origin_no_grid")


def supplementary_s2(root: Path) -> None:
    df = pd.read_csv(root / "figures/source_data/supplementary_figure_s2_modis_provenance_source_v037.csv")
    total = df.groupby("variable")["rows"].sum().rename("total")
    wide = df.pivot_table(index="variable", columns="source", values="rows", aggfunc="sum").fillna(0)
    pct = wide.div(total, axis=0) * 100
    order = ["modis_vi_obs", "modis_vi_good_fraction", "modis_ndvi", "modis_lst_night_obs", "modis_lst_night_good_fraction", "modis_lst_night_c", "modis_lst_day_obs", "modis_lst_day_good_fraction", "modis_lst_day_c", "modis_evi"]
    pct = pct.reindex([x for x in order if x in pct.index])
    fig, ax = plt.subplots(figsize=(10.0, 5.6), constrained_layout=True)
    left = np.zeros(len(pct))
    srcs = [("appeears_partial", COLORS["blue"], "appeears partial"), ("gee_fallback", COLORS["orange"], "gee fallback"), ("missing_after_qa", COLORS["grey"], "missing after qa")]
    y = np.arange(len(pct))
    for col, color, label in srcs:
        vals = pct[col].values if col in pct.columns else np.zeros(len(pct))
        ax.barh(y, vals, left=left, color=color, label=label)
        left += vals
    ax.set_yticks(y)
    ax.set_yticklabels(pct.index)
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.set_xlabel("Rows, %")
    ax.set_title("MODIS provenance and remaining QA/cloud missingness")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=3, frameon=True)
    strip(ax)
    save(fig, root / "figures/supplementary/Supplementary_Figure_S2_MODIS_provenance_no_grid")


def supplementary_s3(root: Path) -> None:
    df = pd.read_csv(root / "figures/source_data/supplementary_figure_s3_modis_spatial_distribution_source_v037.csv")
    panels = [
        ("mean_ndvi", "Mean NDVI", "NDVI", "viridis", (0.2, 0.9)),
        ("mean_evi", "Mean EVI", "EVI", "viridis", (0.1, 0.7)),
        ("mean_lst_day_c", "Mean daytime LST", "Degrees C", "magma", (20, 40)),
        ("lst_day_coverage_pct", "Daytime LST availability", "Available months, %", "cividis", (0, 100)),
    ]
    fig, axes = plt.subplots(2, 2, figsize=(8.8, 8.6), constrained_layout=True)
    for i, (ax, (col, title, cblabel, cmap, limits)) in enumerate(zip(axes.ravel(), panels)):
        sc = ax.scatter(df["longitude"], df["latitude"], c=df[col], s=3, cmap=cmap, vmin=limits[0], vmax=limits[1], linewidths=0)
        ax.set_title(title)
        ax.set_xlabel("Longitude")
        ax.set_ylabel("Latitude")
        panel_label(ax, "ABCD"[i]); strip(ax)
        cb = fig.colorbar(sc, ax=ax, fraction=0.046, pad=0.04)
        cb.set_label(cblabel)
    fig.suptitle("Spatial distribution of MODIS covariates by municipality, Brazil, 2007-2021", fontsize=13)
    save(fig, root / "figures/supplementary/Supplementary_Figure_S3_MODIS_spatial_distribution_no_grid")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path("."))
    args = parser.parse_args()
    root = args.root.resolve()
    setup()
    figure1(root)
    figure2(root)
    figure3(root)
    supplementary_s1(root)
    supplementary_s2(root)
    supplementary_s3(root)
    print("[FIGURES] regenerated deterministic no-grid figures")


if __name__ == "__main__":
    main()
