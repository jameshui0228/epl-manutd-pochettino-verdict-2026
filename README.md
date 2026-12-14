# Should INEOS Sack Pochettino Now? A 10,000-Run Boardroom Verdict After Manchester United's Defeat to 20th-Place Crystal Palace
### Series Part 2 (As of December 14, 2026 · EPL GW15): 59 Match Logs, 478 Real 2D Shot Coordinates, Chelsea 23/24 Precedent & Counterfactual Relegation Modeling

[한국어 README 보기](README.ko.md) · [KU-SDA Magazine Feature (Korean Markdown)](ku_sda_manutd_pochettino_verdict_2026.md) · [Print PDF (11p)](ku_sda_manutd_pochettino_verdict_2026.pdf) · [Series Part 1 (Dec 8, 2026)](https://github.com/jameshui0228/epl-manutd-carrick-pochettino-2026)

---

## Executive Summary (Live GW15 Crisis — December 14, 2026)

Six days after [Part 1](https://github.com/jameshui0228/epl-manutd-carrick-pochettino-2026) warned of a `33.7%` relegation risk (`61.4%` under injury stress), Manchester United lost **`1–2` away to 20th-place Crystal Palace** on December 13, 2026—falling **level on `11 points` with dead last (`2W-5D-8L`, `19 GF / 32 GA`)**. Mauricio Pochettino tied a **68-year club record** for the worst 5-game league start (`1W-4L`, `5 GF / 13 GA`), Director of Football **Jason Wilcox** was ousted (with Recruitment Director **Christopher Vivell** taking over January plans on an approx. `£50M` baseline budget), and sack pressure boiled over.

Combining **59 raw ESPN match JSONs** (`53` EPL + `6` UCL including Dec 8 `1–1` vs RB Leipzig `8–28` shots), **510 live Official FPL Opta logs through GW15** (`r = 0.9990 / 0.9904` vs `xgmind`), **478 exact `(x, y)` 2D shot coordinates**, **226 assisted-shot chains**, **Pochettino's full 38-match Chelsea 2023/24 precedent**, and **10,000x 231-fixture counterfactual simulations**, this Part 2 report answers one boardroom question: **sack now, or hold?**

### Five Core Findings

1. **Panic-Sacking Pochettino Now Nearly TRIPLES Relegation Risk (`11.7% → 34.1%`)**
   - Keeping Pochettino and letting Pure 11v11 performance normalize (`2.15 / 1.86`) yields **`11.7%` relegation (`46.1 pts`, `#14`)**.
   - Firing him now triggers a **3rd mid-season defensive rule-clash** right across the festive 5-match gauntlet (`Arsenal A → Nott'm Forest H [6-pointer] → Sunderland H [6-pointer] → Brighton A → Newcastle H`), ripping **`-2.77 xPts` (`7.41 → 4.64 pts`)** off the stretch and pushing relegation to **`34.1%` (`40.8 pts`, `#16`)**.
   - Yet doing *nothing* defensively also spells disaster (**`57.6%`** at Poch's raw 5G pace; **`65.0%`** under continued injury stress). The only winning move is **Keep Pochettino + Jan 1 EPL-ready CB/LB upgrades (`xGA 1.86 → 1.40`, slashing relegation to `2.4%`, `51.3 pts`)**.
2. **The Chelsea 23/24 Precedent vs. Old Trafford's Defensive Chasm**
   - At Chelsea 23/24, Pochettino started slowly (`1.27 PPG` in GW1–15) before surging (`2.15 PPG` in GW26–38)—**but his Chelsea defense held steady at `1.52–1.58 xGA` all year**.
   - At United, his Pure 11v11 attack (`2.22 xG/G`) already beats late-season Chelsea (`2.14`), yet his defense leaks **`1.86 xGA` (`2.36` raw)** with opponent shot quality (`Opp xG/Sh`) climbing `+66%` (`Carrick 25/26 0.104 → Poch 11v11 0.173 → 20th-place Palace 0.207!`).
3. **478 Real 2D Shots: Attack Improved (`-2.5m` Closer), Counter-Attack Highway Opened (`0 → 6` Fast-Breaks)**
   - Under Pochettino Pure 11v11 (`4G`), Man Utd jumped from `54.9% → 65.5%` in-box shots (`+10.6%p`), cut median shot distance **`19.4m → 16.9m`**, and lifted `xG/Sh` `0.086 → 0.103`.
   - Defensively, opponent fast-break shots exploded from **`0` in 10 games under Carrick** to **`6` in 5 games under Pochettino** (including Mateta's `35'` opener at Selhurst Park).
4. **The ‘Luke Shaw Myth’ Busted & All 9 Defenders/GK Plunging YoY**
   - Even with Luke Shaw playing `90'` at Palace, missing Martínez & Yoro forced `Maguire + 19yo Ayden Heaven` (`2.71 xGC/90` under Poch 11v11!) to bleed `1.86 xGA` in 62 minutes.
   - YoY Opta `BPS/90` rose for 7 midfielders/attackers (`Cunha +5.9`, `Mainoo +4.0`, `Tielemans +4.0`) while **all 8 defenders + GK Lammens plunged** (`Martínez -14.5`, `Mazraoui -13.5`, `Heaven -12.3`, `Maguire -10.6`, `De Ligt -7.4`, `Yoro -6.9`, `Dalot -5.3`, `Lammens -3.4`, `Shaw -2.3`).
5. **Who Wasted `#4` Attack (`27.48 xG → 19 GF`, `-8.48`) & Vivell's `£50M` January Priority**
   - After clinical #9 **Benjamin Šeško (`+0.61`)** went down after `76'`, `12` of `15` shooters went negative (`Mbeumo -1.62`, `Amad -1.56`, `Mount -1.40`, `Maguire -1.38`, `Rashford -0.94`). **Bruno Fernandes (`46` of `226` assisted shots = `20.4%`)** keeps chance creation elite; survival depends on cutting `xGA` by `-0.40` via EPL-ready CB/LB recruits (**Calvin Bassey**, **Antonee Robinson / David Raum**) plus a cost-effective box finisher (**Roberto Fernández / Dušan Vlahović**).

---

## Quick Verification & Reproduction

```bash
python3 portfolio_demo.py
pip install -r requirements.txt
python3 scripts/reproduce_all_charts.py
```

## Key Visuals

![Chelsea 23/24 Precedent & 53-Match Shot Quality](outputs/fig1_chelsea2324_precedent_and_buildup.png)
![478 Real 2D Shot Coordinates: Attack Gain vs Counter-Attack Leak](outputs/fig3_478_2d_shot_map_carrick_vs_poch.png)
![10,000x Boardroom Verdict: Sack Now (34.1%) vs Keep + Jan Fix (2.4%)](outputs/fig7_boardroom_verdict_sack_vs_keep_mc.png)
![Festive 5-Match Survival Gauntlet & xGA Sensitivity Curve](outputs/fig8_festive_5matches_and_xga_survival_curve.png)
