"""Standalone verification summary for Man Utd Part 2: Pochettino Sack vs Keep Verdict (As of 2026-12-14, GW15)."""
from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "outputs"


def main():
    ch = pd.read_csv(OUT / "poch_chelsea_2324_38matches.csv")
    fp53 = pd.read_csv(OUT / "mun_53_epl_buildup_fingerprint.csv")
    m15 = pd.read_csv(OUT / "mun_2627_15matches_master.csv")
    shots = pd.read_csv(OUT / "mun_2627_shots_2d.csv")
    feed = pd.read_csv(OUT / "mun_2627_shot_creation_feeders.csv")
    pl = pd.read_csv(OUT / "mun_2627_player_finishing_and_roles.csv")
    onoff = pd.read_csv(OUT / "mun_2627_onoff_xga90_11v11_gw15.csv")
    mc_sc = pd.read_csv(OUT / "mun_mc_sack_vs_keep_scenarios.csv")
    mc_ha = pd.read_csv(OUT / "mun_mc_historical_audit_gw15.csv")
    fest = pd.read_csv(OUT / "mun_festive_5matches_gw16_20.csv")

    print("=" * 96)
    print("MANCHESTER UNITED 2026/27 PART 2: POCHETTINO SACK VS KEEP VERDICT (LIVE GW15 · 2026-12-14)")
    print("=" * 96)
    print("Table: #19 (2W-5D-8L, 11 pts, 19 GF, 32 GA, -13 GD) — TIED ON POINTS WITH #20 CRYSTAL PALACE!")
    print("EPL Ranks: Attack xG 27.48 (#4) | Defense xGA 29.66 (#19) | Finishing -8.48 (#18)")
    print("Cross-Validation (FPL Opta vs xgmind, 9 overlapping 26/27 EPL matches): xG r=0.9990 | xGA r=0.9904")

    print("\n[1] POCHETTINO CHELSEA 23/24 PRECEDENT (38G) vs MAN UTD 53 EPL MATCHES")
    for lbl, sub in [
        ("Chelsea 23/24 Early (1-15R)", ch[ch["gw"] <= 15]),
        ("Chelsea 23/24 Surge (26-38R)", ch[ch["gw"] >= 26]),
    ]:
        print(f"  {lbl:30s}: PPG={sub['pts'].mean():.2f} | GF/GA={sub['gf'].mean():.2f}/{sub['ga'].mean():.2f} | xG/xGA={sub['xg'].mean():.2f}/{sub['xga'].mean():.2f}")
    for lbl, sub in [
        ("Amorim Man Utd 25/26 (20G)", fp53[fp53["era"] == "Amorim_2526"]),
        ("Carrick Man Utd 25/26 (17G)", fp53[fp53["era"] == "Carrick_2526"]),
        ("Carrick Man Utd 26/27 (10G)", fp53[fp53["era"] == "Carrick_2627"]),
        ("Poch Man Utd All (5G)", fp53[fp53["era"] == "Pochettino_2627"]),
        ("Poch Pure 11v11 (4G)", fp53[(fp53["season"] == 2026) & (fp53["gw"].isin([12, 13, 14, 15]))]),
    ]:
        print(f"  {lbl:30s}: PPG={sub['pts'].mean():.2f} | xG/xGA={sub['xg'].mean():.2f}/{sub['xga'].mean():.2f} | Cross={sub['crosses'].mean():4.1f} | Opp xG/Sh={sub['opp_xg_per_shot'].mean():.3f}")

    print(f"\n[2] 478 REAL 2D SHOT COORDINATES (CARRICK 26/27 vs POCHETTINO 5G)")
    for side in ["MUN", "OPP"]:
        for lbl, mask in [
            ("Carrick 10G", (shots["side"] == side) & (shots["era"] == "Carrick_2627")),
            ("Poch All 5G", (shots["side"] == side) & (shots["era"] == "Pochettino_2627")),
            ("Poch 11v11 4G", (shots["side"] == side) & (shots["era"] == "Pochettino_2627") & (shots["is_11v11"])),
        ]:
            s = shots[mask]
            print(f"  {side} {lbl:14s}: N={len(s):3d} | InBox={s['in_box'].mean()*100:4.1f}% | MedDist={s['dist_m'].median():4.1f}m | FastBreaks={int(s['is_fastbreak'].sum()):2d} | Goals={int(s['is_goal'].sum()):2d}")

    print("\n[3] PURE 11v11 DEFENDER ON/OFF xGA/90 (14G EXCL. GW11 ANFIELD 8' RED)")
    for _, r in onoff.iterrows():
        print(f"  {r['player']:16s} (ON {int(r['on_mins']):4d}'): ON={r['on_xga90']:.2f} vs OFF={r['off_xga90']:.2f} | Delta={r['delta_xga90']:+.2f}/90")

    print(f"\n[4] FINISHING BLAME (-8.48) & 226 ASSISTED-SHOT FEEDERS (THROUGH-BALLS={int(feed['is_throughball'].sum())}/226)")
    for _, r in pl[pl["xG"] >= 0.35].sort_values("G_minus_xG").head(6).iterrows():
        print(f"  Miss Leader {r['player']:14s}: G={int(r['G'])} vs xG={r['xG']:.2f} | Diff={r['G_minus_xG']:+.2f} | BPS90={r['BPS90']:.1f}")
    top_f = feed.groupby("assister").size().sort_values(ascending=False).head(5)
    print("  Top Feeders:", ", ".join(f"{k}={v}" for k, v in top_f.items()))

    print("\n[5] 10,000x POISSON HISTORICAL AUDIT & REMAINING 231-FIXTURE BOARDROOM VERDICT")
    for _, r in mc_ha.iterrows():
        print(f"  {r['segment']:26s} Act={int(r['actual_pts']):2d} | xPts={r['xPts']:5.2f} (90% CI [{int(r['ci90_low']):2d},{int(r['ci90_high']):2d}]) | P(<=Act)={r['p_le_act']:5.2f}%")
    print("-" * 96)
    for _, r in mc_sc.iterrows():
        print(f"  {r['scenario']:28s} Pts={r['mean_pts']:4.1f} (Med #{int(r['med_rank']):2d}) | Relegation={r['releg_pct']:5.1f}% | Top10={r['top10_pct']:4.1f}%")

    print("\n[6] GW16–20 FESTIVE SURVIVAL GAUNTLET EXPECTED POINTS (KEEP vs PANIC SACK vs FIX)")
    for mnm in ["Keep_Poch_11v11", "Panic_Sack_Shock", "Keep_Plus_Defense_Fix"]:
        s = fest[fest["mode"] == mnm]
        print(f"  {mnm:24s}: Total xPts = {s['xPts'].sum():.2f} / 15.00")
    print("=" * 96)

    manifest = {
        "as_of": "2026-12-14",
        "series": "Man Utd 2026/27 Crisis Study — Part 2 (Pochettino Sack vs Keep Verdict)",
        "part1_repo": "https://github.com/jameshui0228/epl-manutd-carrick-pochettino-2026",
        "league_position": 19,
        "points": 11,
        "record": "2W-5D-8L",
        "xg_total": 27.48,
        "xg_rank": 4,
        "xga_total": 29.66,
        "xga_rank": 19,
        "finishing_delta": -8.48,
        "cross_val_r": {"xg": 0.9990, "xga": 0.9904},
        "poch_5g_epl": {"W": 1, "D": 0, "L": 4, "gf": 5, "ga": 13, "raw_xg": 1.90, "raw_xga": 2.36},
        "poch_pure_11v11_4g": {"xg": 2.22, "xga": 1.86, "xgd": 0.36, "opp_xg_per_shot": 0.173, "palace_opp_xg_per_shot": 0.207},
        "relegation_odds_pct_231_fixtures": {
            "S4_keep_plus_jan_fixes": 2.4,
            "S2_keep_11v11_norm": 11.7,
            "S3_panic_sack_now_3rd_manager": 34.1,
            "S0_season_avg_15g": 36.1,
            "S1_poch_raw_5g_pace": 57.6,
            "S5_injury_spiral_no_fix": 65.0
        },
        "festive_5match_xpts": {"keep": 7.41, "panic_sack": 4.64, "keep_plus_fix": 8.78}
    }
    (OUT / "manutd_p2_verified.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
