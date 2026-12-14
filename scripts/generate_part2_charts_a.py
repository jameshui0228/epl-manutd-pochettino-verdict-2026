"""Generate Part 2 high-readability 2-panel charts fig1–fig4 (Man Utd Pochettino Sack vs Keep Verdict, GW15)."""
from pathlib import Path
import warnings
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

warnings.filterwarnings("ignore", category=UserWarning)

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "outputs"

plt.rcParams["font.family"] = "Apple SD Gothic Neo"
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.facecolor"] = "#FFFFFF"
plt.rcParams["axes.facecolor"] = "#FFFFFF"
plt.rcParams["axes.edgecolor"] = "#CBD5E1"
plt.rcParams["axes.linewidth"] = 0.9
plt.rcParams["axes.spines.top"] = False
plt.rcParams["axes.spines.right"] = False

C_RED = "#DA291C"      # Man Utd Crimson
C_DARK = "#1E293B"     # Slate Ink
C_NAVY = "#132257"     # Analytical Navy
C_TEAL = "#0D9488"     # Safe / Positive
C_AMBER = "#D97706"    # Warning
C_PURPLE = "#6D28D9"   # Historical Precedent
C_SLATE = "#64748B"
C_BG = "#F8FAFC"

ch = pd.read_csv(OUT / "poch_chelsea_2324_38matches.csv")
epl53 = pd.read_csv(OUT / "mun_53_epl_buildup_fingerprint.csv")
st15 = pd.read_csv(OUT / "epl_2627_standings_gw15.csv")
m15 = pd.read_csv(OUT / "mun_2627_15matches_master.csv")
shots = pd.read_csv(OUT / "mun_2627_shots_2d.csv")
onoff = pd.read_csv(OUT / "mun_2627_onoff_xga90_11v11_gw15.csv")

# =============================================================================
# FIG 1: POCHETTINO CHELSEA 23/24 PRECEDENT vs MAN UTD + 53-MATCH BUILD-UP FINGERPRINT
# =============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 6.0), dpi=260, gridspec_kw={"width_ratios": [1.06, 1.14]})
fig.subplots_adjust(left=0.07, right=0.94, top=0.80, bottom=0.14, wspace=0.28)
fig.suptitle("포체티노 첼시 23/24 선례와의 결정적 차이: 공격은 살렸지만 수비 구멍이 다르다",
             fontsize=14.6, fontweight="bold", color=C_DARK, y=0.95)
fig.text(0.5, 0.882,
         "좌측: 첼시 23/24(xGA 1.52–1.58 고정 속 후반기 대반등) vs 맨유 26/27(xGA 1.86–2.36)  |  우측: 53경기 상대 슈팅 질 급등(+66%)",
         ha="center", fontsize=9.4, color=C_SLATE)

# Left Panel: Career Precedent xG vs xGA
ax1.set_facecolor(C_BG)
ax1.grid(True, ls="--", alpha=0.28, color="#94A3B8")
ax1.axhspan(1.50, 1.60, color=C_PURPLE, alpha=0.10, zorder=1)
ax1.text(1.42, 1.48, "첼시 23/24 포체티노 실점대 (1.52–1.58)", ha="left", va="bottom",
         fontsize=8.2, fontweight="bold", color=C_PURPLE)

pts1 = [
    ("첼시 23/24 초반\n(1–15R · 1.27 PPG)", 1.98, 1.52, C_PURPLE, "o", 105, (-16, -24), "center"),
    ("첼시 23/24 막판\n(26–38R · 2.15 PPG!)", 2.14, 1.58, "#7C3AED", "D", 115, (8, -22), "center"),
    ("캐릭 25/26 (2.29)", 1.59, 1.27, C_TEAL, "s", 110, (10, -2), "left"),
    ("아모림 25/26 (1.55)", 1.79, 1.34, C_NAVY, "s", 100, (10, -4), "left"),
    ("캐릭 26/27 (10G · 0.80)", 1.80, 1.79, C_AMBER, "X", 120, (-8, -16), "center"),
    ("포체티노 순수 11v11\n(4G · 0.75 PPG)", 2.22, 1.86, C_NAVY, "*", 320, (0, -28), "center"),
    ("포체티노 전체 5G\n(안필드 8' 퇴장 포함)", 1.90, 2.36, C_RED, "X", 150, (0, 14), "center"),
]
for lbl, xg, xga, col, mk, sz, off, ha in pts1:
    ax1.scatter(xg, xga, s=sz, c=col, marker=mk, edgecolors="white", lw=1.2, zorder=5)
    is_hi = "포체티노" in lbl or "막판" in lbl
    ax1.annotate(lbl, (xg, xga), xytext=off, textcoords="offset points", ha=ha,
                 fontsize=8.4 if is_hi else 8.0, fontweight="bold" if is_hi else "normal",
                 color=col if is_hi else "#334155")

# Arrow from Chelsea early -> late
ax1.annotate("", xy=(2.12, 1.57), xytext=(2.00, 1.53),
             arrowprops=dict(arrowstyle="-|>", color=C_PURPLE, lw=2.0, mutation_scale=12))
# Arrow from Carrick 26/27 -> Poch 11v11
ax1.annotate("", xy=(2.17, 1.85), xytext=(1.84, 1.80),
             arrowprops=dict(arrowstyle="-|>", color=C_NAVY, lw=2.2, mutation_scale=13))
ax1.text(2.01, 1.78, "공격 +0.42 급등\n수비 1.86 고착", ha="center", va="bottom",
         fontsize=8.0, fontweight="bold", color=C_NAVY,
         bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=C_NAVY, lw=0.8))

ax1.invert_yaxis()
ax1.set_xlim(1.38, 2.46)
ax1.set_ylim(2.55, 1.12)
ax1.set_xlabel("경기당 기대득점 (xG/G · 오른쪽이 강함)", fontsize=9.5, fontweight="bold", color=C_DARK)
ax1.set_ylabel("경기당 기대실점 (xGA/G · 위쪽이 강함)", fontsize=9.5, fontweight="bold", color=C_DARK)
ax1.set_title("① 첼시 23/24 선례 vs 맨유 감독별 궤적", fontsize=10.8, fontweight="bold", color=C_DARK, pad=10)
ax1.tick_params(labelsize=8.8)

# Right Panel: 53-Match EPL Shot Quality & Crosses Fingerprint
eras_ord = [
    ("아모림\n25/26(20G)", epl53[epl53["era"] == "Amorim_2526"]),
    ("캐릭\n25/26(17G)", epl53[epl53["era"] == "Carrick_2526"]),
    ("캐릭\n26/27(10G)", epl53[epl53["era"] == "Carrick_2627"]),
    ("포체티노\n11v11(4G)", epl53[(epl53["season"] == 2026) & (epl53["gw"].isin([12, 13, 14, 15]))]),
    ("15R 팰리스\n(20위 패)", epl53[(epl53["season"] == 2026) & (epl53["gw"] == 15)]),
]
x = np.arange(len(eras_ord))
cross_v = [s[1]["crosses"].mean() for s in eras_ord]
opp_q = [s[1]["opp_xg_per_shot"].mean() for s in eras_ord]
mun_q = [s[1]["xg_per_shot"].mean() for s in eras_ord]

ax2.set_facecolor(C_BG)
ax2.grid(True, axis="y", ls="--", alpha=0.28, color="#94A3B8")
bar_cols = ["#94A3B8", C_TEAL, C_AMBER, C_NAVY, C_RED]
ax2.bar(x, cross_v, width=0.50, color=bar_cols, alpha=0.28, label="경기당 크로스 수 (좌축)")
for xi, cv in zip(x, cross_v):
    ax2.text(xi, 1.0, f"크로스\n{cv:.1f}회", ha="center", va="bottom", fontsize=7.8, fontweight="bold", color="#1E293B")
ax2.set_ylim(0, 34.5)
ax2.set_ylabel("경기당 크로스 시도 수 (회)", fontsize=9.4, fontweight="bold", color=C_SLATE)
ax2.set_xticks(x)
ax2.set_xticklabels([s[0] for s in eras_ord], fontsize=8.5, fontweight="bold", color="#1E293B")
ax2.tick_params(axis="y", labelsize=8.8)

ax2r = ax2.twinx()
ax2r.spines["top"].set_visible(False)
ax2r.spines["right"].set_visible(True)
ax2r.spines["right"].set_color(C_RED)
ax2r.plot(x, opp_q, color=C_RED, lw=2.6, marker="o", ms=7.2, label="상대 슈팅 질 (Opp xG/Sh · 우축)")
ax2r.plot(x, mun_q, color=C_NAVY, lw=2.2, ls="--", marker="s", ms=6.2, label="맨유 슈팅 질 (MUN xG/Sh · 우축)")

for xi, oq, mq in zip(x, opp_q, mun_q):
    ax2r.text(xi, oq + 0.008, f"{oq:.3f}", ha="center", va="bottom", fontsize=8.3, fontweight="bold", color=C_RED)
    ax2r.text(xi, mq - 0.010, f"{mq:.3f}", ha="center", va="top", fontsize=8.2, fontweight="bold", color=C_NAVY)

ax2r.set_ylim(0.035, 0.245)
ax2r.set_ylabel("슈팅 1회당 기대득점 (xG / Shot)", fontsize=9.4, fontweight="bold", color=C_RED)
ax2r.tick_params(axis="y", labelsize=8.8)
ax2.set_title("② 53경기 상대 슈팅 질 악화(+66%)와 팰리스전 크로스 회귀", fontsize=10.4, fontweight="bold", color=C_DARK, pad=10)

h1, l1 = ax2.get_legend_handles_labels()
h2, l2 = ax2r.get_legend_handles_labels()
ax2.legend(h1 + h2, l1 + l2, loc="upper left", fontsize=7.8, frameon=True, facecolor="white")

fig.text(0.94, 0.018, "Data: Official FPL Opta (GW15 Live), ESPN 53 EPL Boxscores & xgmind (Chelsea 23/24, Man Utd 25/26, r=0.999) | KU-SDA 분석",
         ha="right", fontsize=7.9, color=C_SLATE)
fig.savefig(OUT / "fig1_chelsea2324_precedent_and_buildup.png", dpi=260)
plt.close(fig)

# =============================================================================
# FIG 2: LIVE GW15 EPL 20-TEAM PARADOX + POCHETTINO 5-GAME SPLIT-BRAIN ANATOMY
# =============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 5.9), dpi=260, gridspec_kw={"width_ratios": [1.06, 1.12]})
fig.subplots_adjust(left=0.07, right=0.96, top=0.80, bottom=0.14, wspace=0.28)
fig.suptitle("GW15 실시간 역설: 공격 기대득점 리그 4위인데, 승점은 꼴찌 20위와 동률(11점)",
             fontsize=14.6, fontweight="bold", color=C_DARK, y=0.95)
fig.text(0.5, 0.882,
         "좌측: GW15 20구단 공격·수비 지형(맨유 xG 4위·xGA 19위)  |  우측: 포체티노 5경기 경기별 xG vs xGA (순수 11v11 4경기 중 3경기 우세!)",
         ha="center", fontsize=9.4, color=C_SLATE)

ax1.set_facecolor(C_BG)
ax1.grid(True, ls="--", alpha=0.28, color="#94A3B8")
ax1.axvline(st15["xG"].mean(), color="#94A3B8", lw=1.0, ls="--")
ax1.axhline(st15["xGA"].mean(), color="#94A3B8", lw=1.0, ls="--")
ax1.text(30.8, 32.8, "공격 4위(27.5) · 수비 19위(29.7)\n→ 최하위와 동률(11점)", ha="right", va="bottom",
         fontsize=8.1, fontweight="bold", color=C_RED,
         bbox=dict(boxstyle="round,pad=0.22", fc="#FEE2E2", ec=C_RED, lw=0.8))

show_t = {
    "Man Utd": ("맨유 (19위·11점)", (0, 14), "center"),
    "Crystal Palace": ("팰리스 (20위·11점)", (8, 4), "left"),
    "Ipswich Town": ("입스위치 (18위·12점)", (8, 4), "left"),
    "Sunderland": ("선덜랜드 (17위·13점)", (-6, -15), "center"),
    "Nott'm Forest": ("노팅엄 (14위·15점)", (0, 12), "center"),
    "Arsenal": ("아스날 (1위)", (0, -15), "center"),
    "Man City": ("맨시티 (2위)", (0, 12), "center"),
    "Brighton": ("브라이튼 (3위)", (0, -16), "center"),
    "Liverpool": ("리버풀 (4위)", (-10, 10), "right"),
    "Spurs": ("토트넘 (12위·수비1위)", (8, 4), "left"),
}
for _, r in st15.iterrows():
    nm = r["team"]
    is_mu = nm == "Man Utd"
    is_rel = r["Pos"] >= 18 and not is_mu
    is_top = r["Pos"] <= 4
    col = C_RED if is_mu else (C_AMBER if is_rel else (C_TEAL if is_top else "#94A3B8"))
    sz = 320 if is_mu else (85 if (is_rel or is_top) else 52)
    ax1.scatter(r["xG"], r["xGA"], s=sz, c=col, marker="*" if is_mu else "o",
                edgecolors="white", lw=1.0, zorder=6 if is_mu else 4)
    if nm in show_t:
        lbl, off, ha = show_t[nm]
        ax1.annotate(lbl, (r["xG"], r["xGA"]), xytext=off, textcoords="offset points", ha=ha,
                     fontsize=8.8 if is_mu else 8.0, fontweight="bold" if is_mu else "normal",
                     color=C_RED if is_mu else "#334155")

ax1.invert_yaxis()
ax1.set_xlim(14.5, 31.2)
ax1.set_ylim(33.2, 13.5)
ax1.set_xlabel("기대득점 (xG · 맨유 27.48, 리그 4위!)", fontsize=9.4, fontweight="bold", color=C_DARK)
ax1.set_ylabel("기대실점 (xGA · 맨유 29.66, 리그 19위!)", fontsize=9.4, fontweight="bold", color=C_DARK)
ax1.set_title("① GW15 EPL 20구단 공격 vs 수비 역설", fontsize=10.8, fontweight="bold", color=C_DARK, pad=10)
ax1.tick_params(labelsize=8.8)

# Right Panel: Pochettino 5 EPL Games Match-by-Match xG vs xGA
p5 = m15[m15["gw"] >= 11].reset_index(drop=True)
lbls5 = [
    "11R 리버풀(A)\n0–4 패 (8' 퇴장)",
    "12R 브렌트(H)\n0–4 패",
    "13R 뉴캐슬(A)\n1–2 패",
    "14R 코번트리(H)\n3–1 승",
    "15R 팰리스(A·20위)\n1–2 패",
]
x5 = np.arange(5)
w = 0.36
ax2.set_facecolor(C_BG)
ax2.grid(True, axis="y", ls="--", alpha=0.28, color="#94A3B8")
ax2.bar(x5 - w/2, p5["xg"], width=w, color=C_NAVY, alpha=0.88, label="맨유 기대득점 (xG)")
ax2.bar(x5 + w/2, p5["xga"], width=w, color=C_RED, alpha=0.84, label="상대 기대득점 (xGA)")

for i, r in p5.iterrows():
    ax2.text(i - w/2, r["xg"] + 0.08, f"{r['xg']:.2f}", ha="center", va="bottom", fontsize=8.4, fontweight="bold", color=C_NAVY)
    ax2.text(i + w/2, r["xga"] + 0.08, f"{r['xga']:.2f}", ha="center", va="bottom", fontsize=8.4, fontweight="bold", color=C_RED)

ax2.annotate("25–9 슈팅·xG 2.78 우세에도 패배!\n단, 20위 상대 슈팅당 0.207 xG 허용", xy=(4.18, 2.08), xytext=(2.55, 3.82),
             fontsize=8.1, fontweight="bold", color=C_RED, ha="center",
             arrowprops=dict(arrowstyle="->", color=C_RED, lw=1.0),
             bbox=dict(boxstyle="round,pad=0.24", fc="white", ec=C_RED, lw=0.9))

ax2.annotate("8' 퇴장 참사\n(11v11 제외)", xy=(0.18, 4.35), xytext=(1.05, 4.38),
             fontsize=8.0, fontweight="bold", color=C_SLATE, ha="left",
             arrowprops=dict(arrowstyle="->", color=C_SLATE, lw=0.9),
             bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=C_SLATE, lw=0.8))

ax2.set_xticks(x5)
ax2.set_xticklabels(lbls5, fontsize=8.3, fontweight="bold", color="#1E293B")
ax2.set_ylim(0, 4.95)
ax2.set_ylabel("경기별 기대득점 · 기대실점 (xG / xGA)", fontsize=9.4, fontweight="bold", color=C_DARK)
ax2.set_title("② 포체티노 5경기 해부: 68년 만의 1승 4패 이면의 숫자", fontsize=10.6, fontweight="bold", color=C_DARK, pad=10)
ax2.legend(loc="upper right", fontsize=8.2, frameon=True, facecolor="white")
ax2.tick_params(axis="y", labelsize=8.8)

fig.text(0.96, 0.018, "Data: Official FPL Opta GW15 Live (18 teams 15G, Hull/Spurs 14G pending Dec 14 night) | KU-SDA 분석",
         ha="right", fontsize=7.9, color=C_SLATE)
fig.savefig(OUT / "fig2_epl_gw15_paradox_and_poch_5g_split.png", dpi=260)
plt.close(fig)

# =============================================================================
# FIG 3: 478 REAL (x, y) 2D SHOT MAPS — CARRICK 26/27 vs POCHETTINO 5G
# =============================================================================
def draw_half_pitch(ax):
    ax.set_facecolor("#F8FAFC")
    ax.plot([50, 100, 100, 50, 50], [0, 0, 100, 100, 0], color="#64748B", lw=1.3)
    ax.plot([83, 100, 100, 83, 83], [21, 21, 79, 79, 21], color="#64748B", lw=1.3)
    ax.plot([94.5, 100, 100, 94.5, 94.5], [36.8, 36.8, 63.2, 63.2, 36.8], color="#64748B", lw=1.1)
    ax.plot([100, 100], [44.6, 55.4], color=C_RED, lw=4.0)
    ax.scatter([88.5], [50], s=18, c="#64748B", zorder=3)
    arc = patches.Arc((88.5, 50), width=17.4, height=26.6, angle=0, theta1=128, theta2=232, color="#64748B", lw=1.1)
    ax.add_patch(arc)
    ax.set_xlim(52, 101.6)
    ax.set_ylim(-2, 102)
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(False)

fig, axes = plt.subplots(2, 2, figsize=(11.8, 8.2), dpi=260)
fig.subplots_adjust(left=0.03, right=0.97, top=0.83, bottom=0.11, wspace=0.10, hspace=0.35)
fig.suptitle("실제 478개 2D 슈팅 좌표: 포체티노가 공격 거리를 2.5m 당겼지만 역습 고속도로가 열렸다",
             fontsize=14.4, fontweight="bold", color=C_DARK, y=0.955)
fig.text(0.5, 0.892,
         "상단: 공격 박스 비중 54.9%→65.5%(11v11) · 중앙거리 19.4m→16.9m 대개선  |  하단: 상대 역습 슈팅 0회→6회(5G) 폭증!",
         ha="center", fontsize=9.4, color=C_SLATE)

panels3 = [
    (axes[0, 0], "MUN", "Carrick_2627", "① 캐릭 26/27 (10G) 맨유 공격", C_AMBER,
     "193회(19.3/G) · 박스안 54.9% · 중앙거리 19.4m · xG/Sh 0.086"),
    (axes[0, 1], "MUN", "Pochettino_2627", "② 포체티노 (5G) 맨유 공격 — 확실한 개선", C_TEAL,
     "97회(11v11 21.8/G) · 박스안 65.5%(+10.6%p) · 거리 16.9m · 0.103"),
    (axes[1, 0], "OPP", "Carrick_2627", "③ 캐릭 26/27 (10G) 상대 허용 슈팅", C_SLATE,
     "117회(11.7/G) · 18실점 · 상대 빠른 역습 0회 · Opp xG/Sh 0.160"),
    (axes[1, 1], "OPP", "Pochettino_2627", "④ 포체티노 (5G) 상대 허용 슈팅 — 역습 붕괴", C_RED,
     "71회(14.2/G) · 13실점 · 상대 빠른 역습 6회!(0→6) · 팰리스 0.207!"),
]
for ax, side, era, title, col, badge in panels3:
    draw_half_pitch(ax)
    sub = shots[(shots["side"] == side) & (shots["era"] == era)].dropna(subset=["x", "y"])
    non_g = sub[~sub["is_goal"]]
    g_pts = sub[sub["is_goal"]]
    fb_pts = sub[sub["is_fastbreak"]]
    ax.scatter(non_g["x"], non_g["y"], s=36, c=col, alpha=0.38, edgecolors=col, lw=0.6, zorder=4)
    if side == "OPP" and len(fb_pts):
        ax.scatter(fb_pts["x"], fb_pts["y"], s=110, facecolors="none", edgecolors="#0F172A", lw=1.8, zorder=5)
    ax.scatter(g_pts["x"], g_pts["y"], s=175, c="#EF4444" if side == "OPP" else "#F59E0B",
               marker="*", edgecolors="#0F172A", lw=0.95, zorder=6)
    ax.text(0.50, -0.03, badge, transform=ax.transAxes, ha="center", va="top", fontsize=8.1, fontweight="bold", color="#0F172A",
            bbox=dict(boxstyle="round,pad=0.24", fc="white", ec=col, alpha=0.96, lw=1.0))
    ax.set_title(title, fontsize=10.6, fontweight="bold", color=col, pad=7)

axes[1, 1].annotate("검은 테두리=상대 역습 슈팅(6회)\n15R 마테타 35' 역습 선제골 포함!", xy=(94.5, 51.0), xytext=(54.5, 83),
                    fontsize=8.1, fontweight="bold", color=C_RED,
                    arrowprops=dict(arrowstyle="->", color=C_RED, lw=1.0),
                    bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=C_RED, lw=0.9))

h_leg = [
    plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=C_NAVY, markersize=8, alpha=0.6, label="일반 슈팅"),
    plt.Line2D([0], [0], marker="*", color="w", markerfacecolor="#F59E0B", markeredgecolor="#0F172A", markersize=13, label="득점 / 실점 (★)"),
    plt.Line2D([0], [0], marker="o", color="w", markerfacecolor="none", markeredgecolor="#0F172A", markeredgewidth=1.8, markersize=9, label="상대 빠른 역습 허용 (하단)"),
]
fig.legend(handles=h_leg, loc="lower left", ncol=3, fontsize=8.6, frameon=True, facecolor="white", bbox_to_anchor=(0.03, 0.015))
fig.text(0.97, 0.022, "Data: ESPN Play-by-Play 2D Shot Coordinates (26/27 EPL GW1–15, N=478) | KU-SDA 분석",
         ha="right", fontsize=8.0, color=C_SLATE)
fig.savefig(OUT / "fig3_478_2d_shot_map_carrick_vs_poch.png", dpi=260)
plt.close(fig)

# =============================================================================
# FIG 4: DEFENSIVE SPINE ON/OFF (PURE 11v11) + POCHETTINO 4G LUKE SHAW MYTH-BUSTER
# =============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 5.9), dpi=260, gridspec_kw={"width_ratios": [1.10, 1.06]})
fig.subplots_adjust(left=0.14, right=0.96, top=0.80, bottom=0.14, wspace=0.28)
fig.suptitle("‘루크 쇼만 뛰면 된다’는 착각이 깨졌다: 마르티네스·더리흐트 빠진 중앙 붕괴",
             fontsize=14.6, fontweight="bold", color=C_DARK, y=0.95)
fig.text(0.5, 0.882,
         "좌측: 시즌 11v11 수비수별 출전/결장 시 실점 기대치 차이  |  우측: 포체티노 11v11 4경기 수비수별 90분당 기대실점(xGC/90)",
         ha="center", fontsize=9.4, color=C_SLATE)

# Left: Pure 11v11 On/Off delta_xga90 (key defenders/mids)
kr_def = {
    "Dorgu": "도르구 (LB/WB)", "Martinez": "마르티네스 (CB)", "Shaw": "루크 쇼 (LB)",
    "De Ligt": "더리흐트 (CB)", "Maguire": "매과이어 (CB)", "Tielemans": "틸레만스 (CM)",
    "Mainoo": "마이누 (CM)", "Dalot": "달로트 (RB)", "Andrey Santos": "안드레이 산투스",
    "Mazraoui": "마즈라위 (FB)", "Heaven": "19세 헤븐 (CB)", "Yoro": "레니 요로 (CB)"
}
oo_s = onoff.sort_values("delta_xga90", ascending=True).reset_index(drop=True)
y1 = np.arange(len(oo_s))
ax1.set_facecolor(C_BG)
ax1.grid(True, axis="x", ls="--", alpha=0.28, color="#94A3B8")
ax1.axvline(0, color="#334155", lw=1.1)
cols1 = [C_TEAL if v <= -0.35 else (C_RED if v >= 0.40 else "#94A3B8") for v in oo_s["delta_xga90"]]
ax1.barh(y1, oo_s["delta_xga90"], height=0.66, color=cols1, alpha=0.90)
for i, r in oo_s.iterrows():
    v = r["delta_xga90"]
    ax1.text(v + (0.04 if v >= 0 else -0.04), i, f"{v:+.2f} ({r['on_xga90']:.2f})", va="center",
             ha="left" if v >= 0 else "right", fontsize=8.0, fontweight="bold",
             color=C_TEAL if v <= -0.35 else (C_RED if v >= 0.40 else "#334155"))

ax1.set_yticks(y1)
ax1.set_yticklabels([kr_def.get(x, x) for x in oo_s["player"]], fontsize=8.5, fontweight="bold", color="#1E293B")
ax1.set_xlim(-1.18, 1.62)
ax1.set_xlabel("출전 시 - 결장 시 기대실점 차이 (음수일수록 수비 안정)", fontsize=9.2, fontweight="bold", color=C_DARK)
ax1.set_title("① 시즌 순수 11v11(14G) 수비 On/Off xGA/90", fontsize=10.6, fontweight="bold", color=C_DARK, pad=10)
ax1.tick_params(axis="x", labelsize=8.8)

# Right: Pochettino 4G Pure 11v11 Defender xGC/90 (Directly from FPL Opta GW12-15!)
poch_def = [
    ("도르구 (162')", 0.93, C_TEAL),
    ("더리흐트 (166')", 1.41, C_TEAL),
    ("마르티네스 (119')", 1.51, C_TEAL),
    ("루크 쇼 (270')", 1.86, C_AMBER),
    ("매과이어 (256')", 1.90, C_AMBER),
    ("달로트 (281')", 2.00, C_RED),
    ("레니 요로 (183')", 2.16, C_RED),
    ("19세 헤븐 (116')", 2.71, "#991B1B"),
]
y2 = np.arange(len(poch_def))
ax2.set_facecolor(C_BG)
ax2.grid(True, axis="x", ls="--", alpha=0.28, color="#94A3B8")
ax2.axvline(1.55, color=C_PURPLE, ls="--", lw=1.3, label="포체티노 첼시 23/24 평균 (1.55)")
ax2.barh(y2, [r[1] for r in poch_def], height=0.60, color=[r[2] for r in poch_def], alpha=0.90)
for i, (lbl, v, col) in enumerate(poch_def):
    ax2.text(v + 0.05, i, f"{v:.2f} / 90'", va="center", ha="left", fontsize=8.5, fontweight="bold", color=col)

ax2.annotate("15R 팰리스전 쇼 90분 풀타임에도\n매과이어+19세 헤븐 중앙이\n62분 만에 1.86 xGA 허용!",
             xy=(2.71, 7), xytext=(2.05, 1.35),
             fontsize=8.0, fontweight="bold", color="#991B1B", ha="left",
             arrowprops=dict(arrowstyle="->", color="#991B1B", lw=1.0),
             bbox=dict(boxstyle="round,pad=0.24", fc="white", ec="#991B1B", lw=0.9))

ax2.set_yticks(y2)
ax2.set_yticklabels([r[0] for r in poch_def], fontsize=8.8, fontweight="bold", color="#1E293B")
ax2.invert_yaxis()
ax2.set_xlim(0, 3.65)
ax2.set_xlabel("포체티노 11v11 4경기 출전 중 90분당 팀 기대실점 (xGC/90)", fontsize=9.2, fontweight="bold", color=C_DARK)
ax2.set_title("② 포체티노 11v11(GW12–15) 수비수별 실점 노출", fontsize=10.6, fontweight="bold", color=C_DARK, pad=10)
ax2.legend(loc="upper right", fontsize=8.0, frameon=True, facecolor="white")
ax2.tick_params(axis="x", labelsize=8.8)

fig.text(0.96, 0.018, "Data: Official FPL Opta Match Logs (Pure 11v11, Excl. GW11 Anfield 8' Red) | KU-SDA 분석",
         ha="right", fontsize=7.9, color=C_SLATE)
fig.savefig(OUT / "fig4_defensive_spine_onoff_and_shaw_myth.png", dpi=260)
plt.close(fig)

print("Generated Man Utd Part 2 fig1–fig4 cleanly!")
