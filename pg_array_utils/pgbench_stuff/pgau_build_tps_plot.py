import pandas as pd
import matplotlib.pyplot as plt
import sys

# =============================================
# 1. Настройки
# =============================================

USED_BUILD = sys.argv[1]
FUNCTION_NAME = sys.argv[2]

FILES = {
    "rel_18_4": f"{USED_BUILD}/csv_results_rel_18_4/results_rel_18_4_array_{FUNCTION_NAME}.csv",
    "master":   f"{USED_BUILD}/csv_results_master/results_master_array_{FUNCTION_NAME}.csv",
}

FILE_COLORS = {
    "rel_18_4": "tab:blue",
    "master":   "tab:orange",
}

FILE_STYLES = {
    "rel_18_4": {"linestyle": "--", "marker": "o"},
    "master":   {"linestyle": "-",  "marker": "s"},
}

# =============================================
# 2. Построение графика
# =============================================

fig, ax = plt.subplots(figsize=(9, 6))

all_clients = set()

for label, filename in FILES.items():
    df = pd.read_csv(filename)
    df["ext_tps"] = pd.to_numeric(df["ext_tps"], errors="coerce")
    df = df.dropna(subset=["ext_tps"])

    all_clients.update(df["clients"].dropna().astype(int).unique())

    avg = (
        df.groupby("clients", as_index=False)["ext_tps"]
        .mean()
        .sort_values("clients")
    )

    style = FILE_STYLES[label]
    ax.plot(
        avg["clients"],
        avg["ext_tps"],
        linestyle=style["linestyle"],
        marker=style["marker"],
        color=FILE_COLORS[label],
        linewidth=1.8,
        markersize=6,
        label=label,
    )

# =============================================
# 3. Оформление
# =============================================

ax.set_xlabel("Число клиентов (clients)")
ax.set_ylabel("Среднее ext_tps")
ax.set_title(f"График ext_tps, array_{FUNCTION_NAME}")

ax.set_xscale("log", base=2)
clients_ticks = sorted(all_clients)
ax.set_xticks(clients_ticks)
ax.set_xticklabels(clients_ticks)

ax.grid(True, which="both", linestyle="--", alpha=0.5)
ax.legend()
plt.tight_layout()

# =============================================
# 4. Сохранение и показ
# =============================================

plt.savefig(f"{USED_BUILD}/tps_plots/tps_plot_{FUNCTION_NAME}.png", dpi=200)

show = sys.argv[3]
if show == "1":
    plt.show()
