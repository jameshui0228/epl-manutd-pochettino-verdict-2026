"""Generate Part 2 high-readability 2-panel charts fig5–fig8 (Finishing Blame, Role Map, Sack vs Keep MC, Survival Plan)."""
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

C_RED = "#DA291C"
C_DARK = "#1E293B"
C_NAVY = "#132257"
C_TEAL = "#0D9488"
C_AMBER = "#D97706"
C_SLATE = "#64748B"
C_BG = "#F8FAFC"

pl = pd.read_csv(OUT / "mun_2627_player_finishing_and_roles.csv")
feed = pd.read_csv(OUT / "mun_2627_shot_creation_feeders.csv")
mc_sc = pd.read_csv(OUT / "mun_mc_sack_vs_keep_scenarios.csv")
mc_ha = pd.read_csv(OUT / "mun_mc_historical_audit_gw15.csv")
mc_npz = np.load(OUT / "mun_mc_dists.npz")
fest = pd.read_csv(OUT / "mun_festive_5matches_gw16_20.csv")
sens = pd.read_csv(OUT / "mun_xga_survival_sensitivity.csv")

# =============================================================================
# FIG 5: FINISHING BLAME (-8.48 GF-xG) + 226 ASSISTED-SHOT FEEDERS
# =============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 5.9), dpi=260, gridspec_kw={"width_ratios": [1.08, 1.08]})
fig.subplots_adjust(left=0.15, right=0.96, top=0.80, bottom=0.14, wspace=0.30)
fig.suptitle("리그 4위 공격(27.48 xG)을 누가 날려 먹었나: 결정력 -8.48과 브루노 편중",
             fontsize=14.6, fontweight="bold", color=C_DARK, y=0.95)
fig.text(0.5, 0.882,
         "좌측: 선수별 실제 득점 - 기대득점(G - xG, 리그 18위 결정력)  |  우측: 15경기 226개 어시스트 슈팅 창출자(브루노 압도적 1위)",
         ha="center", fontsize=9.4, color=C_SLATE)

# Left: Finishing Blame (Top 13 shooters with xG >= 0.35)
fin = pl[pl["xG"] >= 0.35].sort_values("G_minus_xG", ascending=True).reset_index(drop=True)
kr_pl = {
    "Mbeumo": "음뵈모 (5G/6.6)", "Amad": "아마드 (0G/1.6)", "Mount": "마운트 (0G/1.4)",
    "Maguire": "매과이어 (0G/1.4)", "Rashford": "래시포드 (0G/0.9)", "Dorgu": "도르구 (1G/1.9)",
    "Mainoo": "마이누 (0G/0.5)", "Lacey": "19세 레이시 (0G/0.4)", "Zirkzee": "지르크지 (1G/1.4)",
    "Dalot": "달로트 (0G/0.4)", "Tielemans": "틸레만스 (1G/1.2)", "B.Fernandes": "브루노 (5G/5.0)",
    "Shaw": "루크 쇼 (1G/0.6)", "Cunha": "쿠냐 (3G/2.5)", "Šeško": "세슈코 (1G/0.4·부상)"
}
yf = np.arange(len(fin))
ax1.set_facecolor(C_BG)
ax1.grid(True, axis="x", ls="--", alpha=0.28, color="#94A3B8")
ax1.axvline(0, color="#334155", lw=1.1)
fcols = [C_RED if v <= -0.80 else (C_AMBER if v < -0.10 else (C_TEAL if v >= 0.25 else C_SLATE)) for v in fin["G_minus_xG"]]
ax1.barh(yf, fin["G_minus_xG"], height=0.66, color=fcols, alpha=0.90)
for i, r in fin.iterrows():
    v = r["G_minus_xG"]
    ax1.text(v + (0.05 if v >= 0 else -0.05), i, f"{v:+.2f}", va="center",
             ha="left" if v >= 0 else "right", fontsize=8.0, fontweight="bold",
             color=C_RED if v <= -0.80 else (C_TEAL if v >= 0.25 else "#334155"))

ax1.annotate("유일한 정통 9번 세슈코\n76분 뛰고 부상 이탈!", xy=(0.90, len(fin)-1), xytext=(0.20, 6.2),
             fontsize=8.0, fontweight="bold", color=C_TEAL, ha="left",
             arrowprops=dict(arrowstyle="->", color=C_TEAL, lw=0.9, connectionstyle="arc3,rad=0.18"),
             bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=C_TEAL, lw=0.8))

ax1.set_yticks(yf)
ax1.set_yticklabels([kr_pl.get(x, x) for x in fin["player"]], fontsize=8.1, fontweight="bold", color="#1E293B")
ax1.set_xlim(-2.08, 1.32)
ax1.set_xlabel("실제 득점 - 기대득점 (G - xG · 팀 합계 -8.48!)", fontsize=9.3, fontweight="bold", color=C_DARK)
ax1.set_title("① 결정력 누수 추적: 15명 중 12명이 기대치 미달", fontsize=10.6, fontweight="bold", color=C_DARK, pad=10)
ax1.tick_params(axis="x", labelsize=8.8)

# Right: Top 10 Assisted-Shot Feeders (N=226)
ft = feed.groupby("assister").agg(
    tot=("gw", "count"),
    op=("is_setpiece", lambda s: (~s).sum()),
    sp=("is_setpiece", "sum"),
    tb=("is_throughball", "sum")
).sort_values("tot", ascending=False).head(10).reset_index()

kr_fd = {
    "Bruno Fernandes": "브루노 페르난데스", "Bryan Mbeumo": "브라이언 음뵈모",
    "Diogo Dalot": "디오구 달로트", "Youri Tielemans": "유리 틸레만스",
    "Matheus Cunha": "마테우스 쿠냐", "Marcus Rashford": "마커스 래시포드",
    "Kobbie Mainoo": "코비 마이누", "Joshua Zirkzee": "조슈아 지르크지",
    "Mason Mount": "메이슨 마운트", "Leny Yoro": "레니 요로 (CB)"
}
y2 = np.arange(len(ft))
ax2.set_facecolor(C_BG)
ax2.grid(True, axis="x", ls="--", alpha=0.28, color="#94A3B8")
ax2.barh(y2, ft["op"], height=0.62, color=C_NAVY, alpha=0.88, label="오픈플레이 기회 창출")
ax2.barh(y2, ft["sp"], left=ft["op"], height=0.62, color=C_AMBER, alpha=0.86, label="세트피스 기회 창출")

for i, r in ft.iterrows():
    ex = " (팀 20.4% 독점!)" if i == 0 else ""
    ax2.text(r["tot"] + 0.6, i, f"{int(r['tot'])}회{ex}", va="center", ha="left",
             fontsize=8.2, fontweight="bold", color=C_RED if i == 0 else "#1E293B")

ax2.text(55.5, 8.8, "찬스 창출은 정상(226회·스루패스 10회)\n문제는 '박스 안 킬러' 부재와\n15R 딘 헨더슨 선방(7세이브)!",
         ha="right", va="bottom", fontsize=8.0, fontweight="bold", color=C_NAVY,
         bbox=dict(boxstyle="round,pad=0.24", fc="white", ec=C_NAVY, lw=0.8))

ax2.set_yticks(y2)
ax2.set_yticklabels([kr_fd.get(x, x) for x in ft["assister"]], fontsize=8.4, fontweight="bold", color="#1E293B")
ax2.invert_yaxis()
ax2.set_xlim(0, 58)
ax2.set_xlabel("26/27 EPL 15경기 슈팅 연결 키패스 (총 226회)", fontsize=9.3, fontweight="bold", color=C_DARK)
ax2.set_title("② 누가 27.48 xG를 만드는가: 브루노 46회(2위의 2배)", fontsize=10.5, fontweight="bold", color=C_DARK, pad=10)
ax2.legend(loc="center right", bbox_to_anchor=(0.98, 0.56), fontsize=8.1, frameon=True, facecolor="white")
ax2.tick_params(axis="x", labelsize=8.8)

fig.text(0.96, 0.018, "Data: Official FPL Opta GW15 Live & ESPN Assisted-Shot Chains (N=226) | KU-SDA 분석",
         ha="right", fontsize=7.9, color=C_SLATE)
fig.savefig(OUT / "fig5_finishing_blame_and_226_feeders.png", dpi=260)
plt.close(fig)

# =============================================================================
# FIG 6: OPTA PRACTITIONER ROLE MATRIX + HISTORIC SQUAD SPLIT (YoY BPS/90)
# =============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 6.0), dpi=260, gridspec_kw={"width_ratios": [1.08, 1.08]})
fig.subplots_adjust(left=0.07, right=0.96, top=0.80, bottom=0.13, wspace=0.28)
fig.suptitle("스쿼드의 극단적 두 얼굴: 미드필더·공격수 상승 vs 수비·GK 9명 전원 폭락",
             fontsize=14.6, fontweight="bold", color=C_DARK, y=0.95)
fig.text(0.5, 0.882,
         "좌측: 필드 플레이어 20인 수비 행동 vs 공격 지수(창출+위협)  |  우측: 25/26 대비 26/27 Opta BPS/90 증감(수비진 전원 추락!)",
         ha="center", fontsize=9.4, color=C_SLATE)

of = pl[(pl["pos"] != "GK") & (pl["creat90"].notna())].copy()
of["att_idx"] = of["creat90"] + of["threat90"]

ax1.set_facecolor(C_BG)
ax1.grid(True, ls="--", alpha=0.28, color="#94A3B8")
ax1.axvline(of["def_act90"].median(), color="#94A3B8", lw=1.0, ls="--")
ax1.axhline(of["att_idx"].median(), color="#94A3B8", lw=1.0, ls="--")
ax1.text(3.4, 90.5, "순수 공격 창출·위협\n(래시포드·브루노·지르크지)", ha="left", va="top", fontsize=8.0, fontweight="bold", color=C_NAVY)
ax1.text(16.6, 90.5, "공수 압박 겸장\n(도르구·마운트)", ha="right", va="top", fontsize=8.0, fontweight="bold", color=C_TEAL)

pcol = {"FWD": C_RED, "MID": C_NAVY, "DEF": C_TEAL}
rl = {
    "Rashford": ("래시포드", (8, -2), "left"),
    "B.Fernandes": ("브루노(창출 1위)", (8, 0), "left"),
    "Zirkzee": ("지르크지", (8, -2), "left"),
    "Mbeumo": ("음뵈모", (8, 2), "left"),
    "Dorgu": ("도르구", (8, 2), "left"),
    "Cunha": ("쿠냐", (-8, 2), "right"),
    "Mount": ("마운트", (8, -2), "left"),
    "Amad": ("아마드", (0, -14), "center"),
    "Tielemans": ("틸레만스", (8, 2), "left"),
    "Dalot": ("달로트", (0, 10), "center"),
    "Mainoo": ("마이누(리커버리 1위)", (10, 6), "left"),
    "Andrey Santos": ("산투스", (2, -14), "center"),
    "Yoro": ("요로(수비1위·실점↑)", (-4, -17), "center"),
    "Maguire": ("매과이어", (-10, 0), "right"),
    "Martinez": ("마르티네스", (-8, -2), "right"),
    "Heaven": ("19세 헤븐", (0, -13), "center"),
}
for _, r in of.iterrows():
    nm = r["player"]
    col = pcol.get(r["pos"], C_SLATE)
    hi = nm in ("B.Fernandes", "Rashford", "Mbeumo", "Cunha", "Dorgu", "Mount", "Mainoo", "Yoro", "Heaven", "Zirkzee")
    ax1.scatter(r["def_act90"], r["att_idx"], s=105 if hi else 62, c=col,
                alpha=0.90 if hi else 0.62, edgecolors="#0F172A" if hi else "white", lw=1.1 if hi else 0.7, zorder=5 if hi else 4)
    if nm in rl:
        lbl, off, ha = rl[nm]
        ax1.annotate(lbl, (r["def_act90"], r["att_idx"]), xytext=off, textcoords="offset points", ha=ha,
                     fontsize=7.8 if hi else 7.4, fontweight="bold" if hi else "normal",
                     color=C_RED if nm in ("Yoro", "Heaven") else (C_TEAL if nm in ("Dorgu", "Mount") else "#1E293B"))

ax1.set_xlim(3.0, 17.8)
ax1.set_ylim(-2, 93)
ax1.set_xlabel("90분당 수비 행동 (리커버리 + 태클 + CBI)", fontsize=9.4, fontweight="bold", color=C_DARK)
ax1.set_ylabel("90분당 공격 지수 (Opta Creativity + Threat)", fontsize=9.4, fontweight="bold", color=C_DARK)
ax1.set_title("① 필드 20인 실무 역할 지도 (GW1–15)", fontsize=10.6, fontweight="bold", color=C_DARK, pad=10)
ax1.legend(handles=[
    patches.Patch(color=C_RED, label="공격수"),
    patches.Patch(color=C_NAVY, label="미드필더"),
    patches.Patch(color=C_TEAL, label="수비수"),
], loc="upper right", bbox_to_anchor=(0.98, 0.80), fontsize=7.9, frameon=True, facecolor="white")
ax1.tick_params(labelsize=8.8)

# Right: YoY BPS/90 (exclude 76-min Sesko small sample -> filter mins >= 200)
yoy = pl[(pl["mins"] >= 200) & (pl["delta_BPS90"].notna())].sort_values("delta_BPS90", ascending=True).reset_index(drop=True)
kr_y = {
    "Martinez": "마르티네스 [DEF]", "Mazraoui": "마즈라위 [DEF]", "Heaven": "19세 헤븐 [DEF]",
    "Maguire": "매과이어 [DEF]", "De Ligt": "더리흐트 [DEF]", "Yoro": "레니 요로 [DEF]",
    "Dalot": "달로트 [DEF]", "B.Fernandes": "브루노 [MID]", "Lammens": "라멘스 [GK]",
    "Amad": "아마드 [MID]", "Shaw": "루크 쇼 [DEF]", "Zirkzee": "지르크지 [FWD]",
    "Baleba": "발레바 [MID]", "Mount": "마운트 [MID]", "Andrey Santos": "산투스 [MID]",
    "Mbeumo": "음뵈모 [MID]", "Dorgu": "도르구 [MID]", "Tielemans": "틸레만스 [MID]",
    "Mainoo": "마이누 [MID]", "Cunha": "쿠냐 [MID]"
}
yy = np.arange(len(yoy))
cols_y = [C_RED if p in ("DEF", "GK") else (C_TEAL if v > 0 else C_AMBER) for v, p in zip(yoy["delta_BPS90"], yoy["pos"])]
ax2.set_facecolor(C_BG)
ax2.grid(True, axis="x", ls="--", alpha=0.28, color="#94A3B8")
ax2.axvline(0, color="#334155", lw=1.0)
ax2.barh(yy, yoy["delta_BPS90"], height=0.68, color=cols_y, alpha=0.90)
for i, r in yoy.iterrows():
    v = r["delta_BPS90"]
    ax2.text(v + (0.35 if v >= 0 else -0.35), i, f"{v:+.1f}", va="center",
             ha="left" if v >= 0 else "right", fontsize=7.9, fontweight="bold",
             color=C_RED if r["pos"] in ("DEF", "GK") else "#1E293B")

ax2.annotate("수비수 8명 + GK 1명\n전원 급락! (구조적 수비 붕괴)", xy=(-10.6, 3.0), xytext=(-14.8, 12.2),
             fontsize=8.0, fontweight="bold", color=C_RED,
             arrowprops=dict(arrowstyle="->", color=C_RED, lw=0.9),
             bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=C_RED, lw=0.8))

ax2.set_yticks(yy)
ax2.set_yticklabels([kr_y.get(x, x) for x in yoy["player"]], fontsize=8.0, color="#1E293B")
ax2.set_xlim(-17.8, 9.2)
ax2.set_xlabel("25/26 대비 26/27 Opta BPS/90 증감 (200분+)", fontsize=9.4, fontweight="bold", color=C_DARK)
ax2.set_title("② 시즌별 BPS/90: 토트넘(수비 전원↑)과 정반대!", fontsize=10.6, fontweight="bold", color=C_DARK, pad=10)
ax2.legend(handles=[
    patches.Patch(color=C_RED, label="수비·GK (9명 전원↓)"),
    patches.Patch(color=C_TEAL, label="미드·공격 상승"),
    patches.Patch(color=C_AMBER, label="미드·공격 하락"),
], loc="lower right", fontsize=7.8, frameon=True, facecolor="white")
ax2.tick_params(axis="x", labelsize=8.8)

fig.text(0.96, 0.018, "Data: Official FPL Opta (510 Match Logs through GW15; Creativity/Threat on GW1–14 finalized mins) | KU-SDA 분석",
         ha="right", fontsize=7.9, color=C_SLATE)
fig.savefig(OUT / "fig6_opta_role_matrix_and_yoy_bps_divide.png", dpi=260)
plt.close(fig)

# =============================================================================
# FIG 7: BOARDROOM VERDICT — 10,000x SACK VS KEEP RELEGATION SIMULATION!
# =============================================================================
fig = plt.figure(figsize=(12.2, 6.2), dpi=260)
gs = fig.add_gridspec(2, 2, width_ratios=[0.90, 1.38], wspace=0.28, hspace=0.45,
                      left=0.07, right=0.97, top=0.80, bottom=0.12)
fig.suptitle("보드진 최종 판정(10,000회): 지금 자르면 강등 34.1%(3배↑), 유임+1월 수비 보강 시 2.4%",
             fontsize=14.4, fontweight="bold", color=C_DARK, y=0.95)
fig.text(0.5, 0.882,
         "좌측: 올 시즌 전체(하위 3.8% 불운) & 포체티노 11v11 기대승점 검증  |  우측: 잔여 231경기 6대 보드진 시나리오별 강등 확률",
         ha="center", fontsize=9.4, color=C_SLATE)

axLT = fig.add_subplot(gs[0, 0])
axLT.set_facecolor(C_BG)
d_all = mc_npz["hist_ManUtd_2627_All (15G)"]
axLT.hist(d_all, bins=np.arange(6, 33) - 0.5, density=True, color=C_RED, alpha=0.52, edgecolor="white", lw=0.6)
axLT.axvline(d_all.mean(), color=C_NAVY, ls="--", lw=1.8)
axLT.axvline(11, color=C_RED, lw=2.5)
axLT.text(20.1, 0.102, "기대 19.62점", fontsize=8.3, fontweight="bold", color=C_NAVY, va="top")
axLT.text(11.4, 0.102, "실제 11점\n(하위 3.8%)", fontsize=8.2, fontweight="bold", color=C_RED, va="top")
axLT.set_xlim(6, 31)
axLT.set_ylim(0, 0.115)
axLT.set_ylabel("확률 밀도", fontsize=8.8, fontweight="bold", color=C_DARK)
axLT.set_title("① 26/27 전체 15경기 승점 검증", fontsize=10.2, fontweight="bold", color=C_DARK, pad=6)
axLT.tick_params(labelsize=8.4)

axLB = fig.add_subplot(gs[1, 0])
axLB.set_facecolor(C_BG)
d_p4 = mc_npz["hist_Poch_Pure_11v11 (4G)"]
axLB.hist(d_p4, bins=np.arange(0, 14) - 0.5, density=True, color=C_NAVY, alpha=0.58, edgecolor="white", lw=0.6)
axLB.axvline(d_p4.mean(), color=C_TEAL, ls="--", lw=1.8)
axLB.axvline(3, color=C_RED, lw=2.5)
axLB.text(6.7, 0.215, "기대 6.40점", fontsize=8.3, fontweight="bold", color=C_TEAL, va="top")
axLB.text(3.25, 0.215, "실제 3점\n(하위 13.9%)", fontsize=8.2, fontweight="bold", color=C_RED, va="top")
axLB.set_xlim(-0.5, 12.5)
axLB.set_ylim(0, 0.24)
axLB.set_xlabel("시뮬레이션 승점", fontsize=9.0, fontweight="bold", color=C_DARK)
axLB.set_ylabel("확률 밀도", fontsize=8.8, fontweight="bold", color=C_DARK)
axLB.set_title("② 포체티노 11v11 4경기 승점 검증", fontsize=10.2, fontweight="bold", color=C_DARK, pad=6)
axLB.tick_params(labelsize=8.4)

# Right: 6 Boardroom Scenarios (IQR bars + Relegation % badges!)
axR = fig.add_subplot(gs[:, 1])
axR.set_facecolor(C_BG)
axR.grid(True, axis="x", ls="--", alpha=0.28, color="#94A3B8")
sc_order = [
    ("S4_Keep_Plus_Jan_Fixes", "유임 + 1월 수비 보강\n(xGA 1.40 달성)", C_TEAL),
    ("S2_Poch_Keep_11v11_Norm", "포체티노 유임 (보강無)\n(11v11 2.15/1.86 정상화)", C_NAVY),
    ("S3_Panic_Sack_3rd_Manager", "★ 지금 즉시 경질 시!\n(시즌 3번째 수비 충돌)", C_AMBER),
    ("S0_Season_Avg_15G", "현재 시즌 평균 지속\n(1.83 / 1.98)", C_SLATE),
    ("S1_Poch_Raw_5G_Pace", "포체티노 5G 페이스 지속\n(1.90 / 2.36 붕괴)", C_RED),
    ("S5_Injury_Spiral_No_Fix", "부상 악화 + 보강 실패\n(매과이어·헤븐 고정)", "#7F1D1D"),
]
axR.axvline(38, color=C_RED, ls="--", lw=1.4, alpha=0.80, zorder=2)
axR.text(37.2, 0.10, "잔류 마지노선\n(약 38점)", ha="right", va="center", fontsize=8.2, fontweight="bold", color=C_RED,
         bbox=dict(boxstyle="round,pad=0.20", fc="white", ec=C_RED, alpha=0.94, lw=0.8))

for i, (key, lbl, col) in enumerate(sc_order):
    pts = mc_npz[f"pts_{key}"]
    row = mc_sc[mc_sc["scenario"] == key].iloc[0]
    p10, p25, med, p75, p90 = np.percentile(pts, [10, 25, 50, 75, 90])
    axR.plot([p10, p90], [i, i], color=col, lw=2.4, alpha=0.55, zorder=3)
    axR.plot([p25, p75], [i, i], color=col, lw=10.5, solid_capstyle="butt", alpha=0.92, zorder=4)
    axR.scatter([row["mean_pts"]], [i], s=70, c="white", edgecolors=col, lw=2.0, zorder=6)
    txt = f"{row['mean_pts']:.1f}점 (#{int(row['med_rank'])}) · 강등 {row['releg_pct']:.1f}%"
    axR.text(row["mean_pts"], i - 0.28, txt, ha="center", va="bottom", fontsize=8.6, fontweight="bold", color=col,
             bbox=dict(boxstyle="round,pad=0.12", fc=C_BG, ec="none", alpha=0.92), zorder=7)

axR.set_yticks(range(len(sc_order)))
axR.set_yticklabels([s[1] for s in sc_order], fontsize=8.5, fontweight="bold", color="#1E293B")
axR.invert_yaxis()
axR.set_xlim(24, 65)
axR.set_ylim(5.60, -0.70)
axR.set_xlabel("최종 예상 승점 (굵은 막대=IQR 25–75%, 가는 선=80% 구간)", fontsize=9.2, fontweight="bold", color=C_DARK)
axR.set_title("③ 잔여 231경기 전 구단 시뮬레이션: 경질 vs 유임 (10,000회)", fontsize=10.8, fontweight="bold", color=C_DARK, pad=10)
axR.tick_params(axis="x", labelsize=8.8)

fig.text(0.97, 0.018, "Method: Empirical-Bayes 20-Team Opta Poisson Engine (231 Remaining Fixtures as of Dec 14, 10,000 Runs) | KU-SDA 분석",
         ha="right", fontsize=7.9, color=C_SLATE)
fig.savefig(OUT / "fig7_boardroom_verdict_sack_vs_keep_mc.png", dpi=260)
plt.close(fig)

# =============================================================================
# FIG 8: FESTIVE 5-MATCH SURVIVAL GAUNTLET (GW16-20) + xGA SURVIVAL CURVE
# =============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 6.2), dpi=260, gridspec_kw={"width_ratios": [1.10, 1.06]})
fig.subplots_adjust(left=0.16, right=0.96, top=0.80, bottom=0.22, wspace=0.26)
fig.suptitle("연말 생존 5연전(16R–20R) 대응 시뮬레이션과 수비 개선(xGA) 민감도",
             fontsize=14.6, fontweight="bold", color=C_DARK, y=0.95)
fig.text(0.5, 0.882,
         "좌측: 연말 5연전 경기별 기대 승점(유임 7.41점 vs 경질 충격 4.64점, -2.77점 손실!)  |  우측: xGA 개선에 따른 강등 확률 급락 곡선",
         ha="center", fontsize=9.4, color=C_SLATE)

f_keep = fest[fest["mode"] == "Keep_Poch_11v11"].reset_index(drop=True)
f_sack = fest[fest["mode"] == "Panic_Sack_Shock"].reset_index(drop=True)
f_fix = fest[fest["mode"] == "Keep_Plus_Defense_Fix"].reset_index(drop=True)

opp_kr = {
    "Arsenal": "16R 아스날 (A · 1위)\n12월 20일",
    "Nott'm Forest": "17R 노팅엄 (H · 6점 매치!)\n12월 27일",
    "Sunderland": "18R 선덜랜드 (H · 6점 매치!)\n12월 30일",
    "Brighton": "19R 브라이튼 (A · 3위)\n1월 2일",
    "Newcastle": "20R 뉴캐슬 (H · 9위)\n1월 7일"
}
y5 = np.arange(5)
h = 0.25
ax1.set_facecolor(C_BG)
ax1.grid(True, axis="x", ls="--", alpha=0.28, color="#94A3B8")
ax1.barh(y5 - h, f_fix["xPts"], height=h, color=C_TEAL, alpha=0.92, label="유임+수비보강 (합계 8.78점)")
ax1.barh(y5, f_keep["xPts"], height=h, color=C_NAVY, alpha=0.88, label="포체티노 유임 (합계 7.41점)")
ax1.barh(y5 + h, f_sack["xPts"], height=h, color=C_RED, alpha=0.86, label="즉시 경질 충격 (합계 4.64점)")

for i in range(5):
    ax1.text(f_fix.iloc[i]["xPts"] + 0.04, i - h, f"{f_fix.iloc[i]['xPts']:.2f}", va="center", fontsize=7.9, fontweight="bold", color=C_TEAL)
    ax1.text(f_keep.iloc[i]["xPts"] + 0.04, i, f"{f_keep.iloc[i]['xPts']:.2f}", va="center", fontsize=7.9, fontweight="bold", color=C_NAVY)
    ax1.text(f_sack.iloc[i]["xPts"] + 0.04, i + h, f"{f_sack.iloc[i]['xPts']:.2f}", va="center", fontsize=7.9, fontweight="bold", color=C_RED)

ax1.set_yticks(y5)
ax1.set_yticklabels([opp_kr[x] for x in f_keep["opp"]], fontsize=8.5, fontweight="bold", color="#1E293B")
ax1.invert_yaxis()
ax1.set_xlim(0, 2.55)
ax1.set_xlabel("경기별 기대 승점 (xPts · 최대 3.00)", fontsize=9.4, fontweight="bold", color=C_DARK)
ax1.set_title("① GW16–20 5연전: 지금 자르면 6점 매치 2경기 직격타", fontsize=10.5, fontweight="bold", color=C_DARK, pad=10)
ax1.legend(loc="upper center", bbox_to_anchor=(0.48, -0.14), ncol=1, fontsize=8.0, frameon=True, facecolor="white")
ax1.tick_params(axis="x", labelsize=8.8)

# Right: xGA Survival Sensitivity Curve
ax2.set_facecolor(C_BG)
ax2.grid(True, ls="--", alpha=0.28, color="#94A3B8")
ax2.plot(sens["target_xGA"], sens["releg_pct_xG210"], color=C_NAVY, lw=3.0, marker="o", ms=7.5, label="공격 유지 시 (xG 2.10/G)")
ax2.plot(sens["target_xGA"], sens["releg_pct_xG175"], color=C_RED, lw=2.4, ls="--", marker="s", ms=6.5, label="공격 저하 시 (xG 1.75/G)")
ax2.fill_between(sens["target_xGA"], sens["releg_pct_xG210"], sens["releg_pct_xG175"], color=C_RED, alpha=0.09)

for xv, yv, txt, off, col in [
    (2.35, 42.3, "현재 5G 실점(2.35)\n강등 42.3% (공격↓ 68%)", (14, -46), C_RED),
    (1.86, 13.3, "현재 11v11(1.86)\n강등 13.3%", (16, 26), C_NAVY),
    (1.45, 2.5, "1월 CB/LB 보강(1.45)\n강등 2.5% 사실상 잔류!", (-142, 6), C_TEAL),
]:
    ax2.annotate(txt, (xv, yv), xytext=off, textcoords="offset points",
                 fontsize=8.2, fontweight="bold", color=col,
                 arrowprops=dict(arrowstyle="->", color=col, lw=1.0),
                 bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=col, lw=0.9))

ax2.invert_xaxis()
ax2.set_xlim(2.48, 1.16)
ax2.set_ylim(-2, 76)
ax2.set_xlabel("잔여 23경기 목표 경기당 기대실점 (xGA/G · 오른쪽일수록 수비 개선)", fontsize=9.2, fontweight="bold", color=C_DARK)
ax2.set_ylabel("최종 강등 확률 (%)", fontsize=9.4, fontweight="bold", color=C_DARK)
ax2.set_title("② 공격이 아니라 '수비 xGA -0.40'이 생존의 열쇠", fontsize=10.6, fontweight="bold", color=C_DARK, pad=10)
ax2.legend(loc="upper right", fontsize=8.3, frameon=True, facecolor="white")
ax2.tick_params(labelsize=8.8)

fig.text(0.96, 0.018, "Data: Official FPL Opta 231 Remaining Fixtures (10,000–50,000 Poisson Runs as of Dec 14) | KU-SDA 분석",
         ha="right", fontsize=7.9, color=C_SLATE)
fig.savefig(OUT / "fig8_festive_5matches_and_xga_survival_curve.png", dpi=260)
plt.close(fig)

print("Generated Man Utd Part 2 fig5–fig8 cleanly!")
