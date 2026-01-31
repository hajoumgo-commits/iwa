import streamlit as st
import hashlib
from datetime import datetime
import pandas as pd
import io

# ============= HELPER: ENERGY TABLE GENERATION =============
def reduce_to_single(n):
    """Reduce number to single digit, preserving Master Numbers 11, 22, 33."""
    if n in (11, 22, 33):
        return n
    while n > 9:
        n = sum(int(d) for d in str(n))
    return n

def generate_energy_markdown_table(
    team1_name, core1, soul1, outer1, creativity1, score1, speed1, defense1, offense1,
    team2_name, core2, soul2, outer2, creativity2, score2, speed2, defense2, offense2,
    day_vib, time_vib, ta1, ta2 # <-- Added time alignments as parameters
):
    # Team 1 totals
    cso1_total = core1 + soul1 + outer1
    cso1_reduced = reduce_to_single(cso1_total)
    cs1_total = core1 + soul1
    cs1_reduced = reduce_to_single(cs1_total)
    co1_total = core1 + outer1
    co1_reduced = reduce_to_single(co1_total)
    so1_total = soul1 + outer1
    so1_reduced = reduce_to_single(so1_total)
    
    # Team 2 totals
    cso2_total = core2 + soul2 + outer2
    cso2_reduced = reduce_to_single(cso2_total)
    cs2_total = core2 + soul2
    cs2_reduced = reduce_to_single(cs2_total)
    co2_total = core2 + outer2
    co2_reduced = reduce_to_single(co2_total)
    so2_total = soul2 + outer2
    so2_reduced = reduce_to_single(so2_total)
    
    # Day + Time (same for both)
    dt_total = day_vib + time_vib
    dt_reduced = reduce_to_single(dt_total)
    
    # Other Observations
    obs1_total = dt_reduced + cso1_reduced
    obs1_reduced = reduce_to_single(obs1_total)
    obs2_total = dt_reduced + cso2_reduced
    obs2_reduced = reduce_to_single(obs2_total)
    
    # --- NEW: Calculate CO_R_DT_R_TEAM1FS, CO_R_DT_R_TEAM2FS, NMT1, NMT2 ---
    co_r_dt_r_team1 = dt_reduced + co1_reduced
    co_r_dt_r_team2 = dt_reduced + co2_reduced
    co_r_dt_r_team1fs = co_r_dt_r_team1 * score1
    co_r_dt_r_team2fs = co_r_dt_r_team2 * score2
    nmt1 = co_r_dt_r_team1fs * ta1 # Use passed time alignment
    nmt2 = co_r_dt_r_team2fs * ta2 # Use passed time alignment
    
    def format_result(total, reduced):
        if total == reduced:
            return f"**{total}**"
        else:
            return f"**{total} → {reduced}**"
    
    cso1_str = f"{core1} + {soul1} + {outer1} = {format_result(cso1_total, cso1_reduced)}"
    cso2_str = f"{core2} + {soul2} + {outer2} = {format_result(cso2_total, cso2_reduced)}"
    dt_str = f"**Day {day_vib} + Time {time_vib} = {format_result(dt_total, dt_reduced)}**"
    cs1_str = f"{core1} + {soul1} = {format_result(cs1_total, cs1_reduced)}"
    cs2_str = f"{core2} + {soul2} = {format_result(cs2_total, cs2_reduced)}"
    co1_str = f"{core1} + {outer1} = {format_result(co1_total, co1_reduced)}"
    co2_str = f"{core2} + {outer2} = {format_result(co2_total, co2_reduced)}"
    so1_str = f"{soul1} + {outer1} = {format_result(so1_total, so1_reduced)}"
    so2_str = f"{soul2} + {outer2} = {format_result(so2_total, so2_reduced)}"
    
    # Other Observations: only show reduction if needed
    obs1_final = f"**{obs1_total} → {obs1_reduced}**" if obs1_total != obs1_reduced else f"**{obs1_total}**"
    obs2_final = f"**{obs2_total} → {obs2_reduced}**" if obs2_total != obs2_reduced else f"**{obs2_total}**"
    obs1_str = f"{dt_reduced} + {cso1_reduced} = {obs1_final}"
    obs2_str = f"{dt_reduced} + {cso2_reduced} = {obs2_final}"
    
    # --- NEW: Calculate the sum of all unreduced values for each team ---
    # This includes: C+SO, D+T, C+S, C+O, S+O, Other Observations
    team1_unreduced_sum = cso1_total + dt_total + cs1_total + co1_total + so1_total + obs1_total
    team1_unreduced_sum_reduced = reduce_to_single(team1_unreduced_sum)
    team2_unreduced_sum = cso2_total + dt_total + cs2_total + co2_total + so2_total + obs2_total
    team2_unreduced_sum_reduced = reduce_to_single(team2_unreduced_sum)
    
    # Format the new sum row
    team1_sum_str = f"{cso1_total} + {dt_total} + {cs1_total} + {co1_total} + {so1_total} + {obs1_total} = {team1_unreduced_sum} → {team1_unreduced_sum_reduced}"
    team2_sum_str = f"{cso2_total} + {dt_total} + {cs2_total} + {co2_total} + {so2_total} + {obs2_total} = {team2_unreduced_sum} → {team2_unreduced_sum_reduced}"
    
    # NEW: Format the new metrics
    co_r_dt_r_team1fs_str = f"**{co_r_dt_r_team1fs:.3f}**"
    co_r_dt_r_team2fs_str = f"**{co_r_dt_r_team2fs:.3f}**"
    nmt1_str = f"**{nmt1:.3f}**"
    nmt2_str = f"**{nmt2:.3f}**"
    
    # Format attributes
    creat1_str = f"**{creativity1:.3f}**"
    creat2_str = f"**{creativity2:.3f}**"
    score1_str = f"**{score1:.3f}**"
    score2_str = f"**{score2:.3f}**"
    speed1_str = f"**{speed1:.3f}**"
    speed2_str = f"**{speed2:.3f}**"
    defense1_str = f"**{defense1:.3f}**"
    defense2_str = f"**{defense2:.3f}**"
    offense1_str = f"**{offense1:.3f}**"
    offense2_str = f"**{offense2:.3f}**"
    
    # NEW: Add the new metrics to the table
    markdown_table = f"""| Step                    | Team 1: {team1_name}           | Team 2: {team2_name}            |
| ----------------------- | --------------------------- | --------------------------- |
| **Core + Soul + Outer** | {cso1_str}     | {cso2_str}      |
| **Day + Time**          | {dt_str} | {dt_str} |
| **Core + Soul**         | {cs1_str}         | {cs2_str}          |
| **Core + Outer**        | {co1_str}         | {co2_str}          |
| **Soul + Outer**        | {so1_str}         | {so2_str}          |
| **Other Observations**  | {obs1_str}          | {obs2_str}               |
| **Sum of All Unreduced Values** | {team1_sum_str} | {team2_sum_str} |
| **Speed**               | {speed1_str}         | {speed2_str}          |
| **Defense**             | {defense1_str}         | {defense2_str}          |
| **Offense**             | {offense1_str}         | {offense2_str}          |
| **Creativity**          | {creat1_str}         | {creat2_str}          |
| **Final Score**         | {score1_str}         | {score2_str}          |
| **CO_R_DT_R_TEAM1FS**   | {co_r_dt_r_team1fs_str}         | {co_r_dt_r_team2fs_str}          |
| **NMT1 (Time Align adj.)** | {nmt1_str}         | {nmt2_str}          |""" # <-- Added new row for NMT
    return markdown_table


def generate_summary_table(
    team1_name, core1, soul1, outer1, score1, speed1,
    team2_name, core2, soul2, outer2, score2, speed2,
    day_vib, time_vib
):
    """Generate a compact summary table with key metrics - same style as Energy Table."""
    # Team 1 calculations
    cso1_total = core1 + soul1 + outer1
    cso1_reduced = reduce_to_single(cso1_total)
    cs1_total = core1 + soul1
    co1_total = core1 + outer1
    so1_total = soul1 + outer1
    
    # Team 2 calculations
    cso2_total = core2 + soul2 + outer2
    cso2_reduced = reduce_to_single(cso2_total)
    cs2_total = core2 + soul2
    co2_total = core2 + outer2
    so2_total = soul2 + outer2
    
    # Day + Time
    dt_total = day_vib + time_vib
    dt_reduced = reduce_to_single(dt_total)
    
    # Other Observations
    obs1_total = dt_reduced + cso1_reduced
    obs2_total = dt_reduced + cso2_reduced
    
    # Sum of all unreduced values
    team1_unreduced_sum = cso1_total + dt_total + cs1_total + co1_total + so1_total + obs1_total
    team1_unreduced_sum_reduced = reduce_to_single(team1_unreduced_sum)
    team2_unreduced_sum = cso2_total + dt_total + cs2_total + co2_total + so2_total + obs2_total
    team2_unreduced_sum_reduced = reduce_to_single(team2_unreduced_sum)
    
    def format_result(total, reduced):
        if total == reduced:
            return f"**{total}**"
        else:
            return f"**{total} → {reduced}**"
    
    # Format strings like Energy Table
    cso1_str = f"{core1} + {soul1} + {outer1} = {format_result(cso1_total, cso1_reduced)}"
    cso2_str = f"{core2} + {soul2} + {outer2} = {format_result(cso2_total, cso2_reduced)}"
    dt_str = f"Day {day_vib} + Time {time_vib} = {format_result(dt_total, dt_reduced)}"
    sum1_str = format_result(team1_unreduced_sum, team1_unreduced_sum_reduced)
    sum2_str = format_result(team2_unreduced_sum, team2_unreduced_sum_reduced)
    
    # Create summary table in same format as Energy Table
    summary_table = f"""| Step | Team 1: {team1_name} | Team 2: {team2_name} |
| --- | --- | --- |
| **Core + Soul + Outer** | {cso1_str} | {cso2_str} |
| **Day + Time** | {dt_str} | {dt_str} |
| **Sum of All Unreduced** | {sum1_str} | {sum2_str} |
| **Speed** | **{speed1:.3f}** | **{speed2:.3f}** |
| **Final Score** | **{score1:.3f}** | **{score2:.3f}** |"""
    
    return summary_table


def generate_csv_row_data(
    team1_name, core1, soul1, outer1, creativity1, score1, speed1, defense1, offense1,
    team2_name, core2, soul2, outer2, creativity2, score2, speed2, defense2, offense2,
    day_vib, time_vib, winner, confidence,
    team1_time_align, team2_time_align, # <-- Added parameters
    team1_day_align, team2_day_align    # <-- Added parameters (could also be added)
):
    """Generate a dictionary with all the calculated data for CSV export"""
    # Team 1 calculations
    cso1_total = core1 + soul1 + outer1
    cso1_reduced = reduce_to_single(cso1_total)
    cs1_total = core1 + soul1
    cs1_reduced = reduce_to_single(cs1_total)
    co1_total = core1 + outer1
    co1_reduced = reduce_to_single(co1_total)
    so1_total = soul1 + outer1
    so1_reduced = reduce_to_single(so1_total)
    
    # Team 2 calculations
    cso2_total = core2 + soul2 + outer2
    cso2_reduced = reduce_to_single(cso2_total)
    cs2_total = core2 + soul2
    cs2_reduced = reduce_to_single(cs2_total)
    co2_total = core2 + outer2
    co2_reduced = reduce_to_single(co2_total)
    so2_total = soul2 + outer2
    so2_reduced = reduce_to_single(so2_total)
    
    # Day + Time
    dt_total = day_vib + time_vib
    dt_reduced = reduce_to_single(dt_total)
    
    # Other Observations
    obs1_total = dt_reduced + cso1_reduced
    obs1_reduced = reduce_to_single(obs1_total)
    obs2_total = dt_reduced + cso2_reduced
    obs2_reduced = reduce_to_single(obs2_total)
    
    # --- NEW: Calculate the specific metrics requested ---
    co_r_dt_r_team1 = dt_reduced + co1_reduced
    co_r_dt_r_team2 = dt_reduced + co2_reduced
    co_r_dt_r_team1fs = co_r_dt_r_team1 * score1
    co_r_dt_r_team2fs = co_r_dt_r_team2 * score2
    team1_sum = cso1_reduced + cs1_reduced + co1_reduced + so1_reduced + dt_reduced
    team2_sum = cso2_reduced + cs2_reduced + co2_reduced + so2_reduced + dt_reduced
    team1_sum_fois_fs = team1_sum * score1
    team2_sum_fois_fs = team2_sum * score2
    fs_crt1 = creativity1 + score1
    fs_crt2 = creativity2 + score2
    co_r_dt_r_team1_fs_crt1 = co_r_dt_r_team1 * fs_crt1
    co_r_dt_r_team2_fs_crt2 = co_r_dt_r_team2 * fs_crt2
    
    # --- NEW: Calculate the Time Alignment * Creativity metrics ---
    ta_cr_team1 = creativity1 * team1_time_align
    ta_cr_team2 = creativity2 * team2_time_align
    ta_cr_fs_team1 = ta_cr_team1 * score1
    ta_cr_fs_team2 = ta_cr_team2 * score2
    
    # --- NEW: Calculate NMT1 and NMT2 ---
    nmt1 = co_r_dt_r_team1fs * team1_time_align
    nmt2 = co_r_dt_r_team2fs * team2_time_align
    
    # --- NEW: Calculate the sum of all unreduced values for each team ---
    team1_unreduced_sum = cso1_total + dt_total + cs1_total + co1_total + so1_total + obs1_total
    team1_unreduced_sum_reduced = reduce_to_single(team1_unreduced_sum)
    team2_unreduced_sum = cso2_total + dt_total + cs2_total + co2_total + so2_total + obs2_total
    team2_unreduced_sum_reduced = reduce_to_single(team2_unreduced_sum)
    
    return {
        'Team1_Name': team1_name,
        'Team1_Core': core1,
        'Team1_Soul': soul1,
        'Team1_Outer': outer1,
        'Team1_CSO_Total': cso1_total,
        'Team1_CSO_Reduced': cso1_reduced,
        'Team1_CS_Total': cs1_total,
        'Team1_CS_Reduced': cs1_reduced,
        'Team1_CO_Total': co1_total,
        'Team1_CO_Reduced': co1_reduced,
        'Team1_SO_Total': so1_total,
        'Team1_SO_Reduced': so1_reduced,
        'Team1_Observations_Total': obs1_total,
        'Team1_Observations_Reduced': obs1_reduced,
        'Team1_Speed': round(speed1, 3),
        'Team1_Defense': round(defense1, 3),
        'Team1_Offense': round(offense1, 3),
        'Team1_Creativity': round(creativity1, 3),
        'Team1_Final_Score': round(score1, 3),
        'Team1_Time_Align': round(team1_time_align, 3), # <-- Added
        'Team1_Day_Align': round(team1_day_align, 3),   # <-- Added
        'Team2_Name': team2_name,
        'Team2_Core': core2,
        'Team2_Soul': soul2,
        'Team2_Outer': outer2,
        'Team2_CSO_Total': cso2_total,
        'Team2_CSO_Reduced': cso2_reduced,
        'Team2_CS_Total': cs2_total,
        'Team2_CS_Reduced': cs2_reduced,
        'Team2_CO_Total': co2_total,
        'Team2_CO_Reduced': co2_reduced,
        'Team2_SO_Total': so2_total,
        'Team2_SO_Reduced': so2_reduced,
        'Team2_Observations_Total': obs2_total,
        'Team2_Observations_Reduced': obs2_reduced,
        'Team2_Speed': round(speed2, 3),
        'Team2_Defense': round(defense2, 3),
        'Team2_Offense': round(offense2, 3),
        'Team2_Creativity': round(creativity2, 3),
        'Team2_Final_Score': round(score2, 3),
        'Team2_Time_Align': round(team2_time_align, 3), # <-- Added
        'Team2_Day_Align': round(team2_day_align, 3),   # <-- Added
        'Day_Vibration': day_vib,
        'Time_Vibration': time_vib,
        'DayTime_Total': dt_total,
        'DayTime_Reduced': dt_reduced,
        'Winner': winner,
        'Confidence': confidence,
        # --- NEW: Add the calculated metrics to the dictionary ---
        'CO_R_DT_R_TEAM1': co_r_dt_r_team1,
        'CO_R_DT_R_TEAM2': co_r_dt_r_team2,
        'CO_R_DT_R_TEAM1FS': co_r_dt_r_team1fs,
        'CO_R_DT_R_TEAM2FS': co_r_dt_r_team2fs,
        'Team1Sum': team1_sum,
        'Team2Sum': team2_sum,
        'Team1SumfoisFS': team1_sum_fois_fs,
        'Team2SumfoisFS': team2_sum_fois_fs,
        'FSCRT1': fs_crt1,
        'FSCRT2': fs_crt2,
        'CO_R_DT_R_TEAM1_FSCRT1': co_r_dt_r_team1_fs_crt1,
        'CO_R_DT_R_TEAM2_FSCRT2': co_r_dt_r_team2_fs_crt2,
        # --- NEW: Add the Time Alignment * Creativity metrics ---
        'TA_CR_Team1': ta_cr_team1,
        'TA_CR_Team2': ta_cr_team2,
        'TA_CR_FS_Team1': ta_cr_fs_team1,
        'TA_CR_FS_Team2': ta_cr_fs_team2,
        # --- NEW: Add NMT1 and NMT2 to the dictionary ---
        'NMT1': nmt1,
        'NMT2': nmt2,
        # --- NEW: Add the sum of all unreduced values to the dictionary ---
        'Team1_Unreduced_Sum': team1_unreduced_sum,
        'Team1_Unreduced_Sum_Reduced': team1_unreduced_sum_reduced,
        'Team2_Unreduced_Sum': team2_unreduced_sum,
        'Team2_Unreduced_Sum_Reduced': team2_unreduced_sum_reduced,
    }

# ============= ADVANCED NUMEROLOGY ANALYZER CLASS =============
class AdvancedNumerologyAnalyzer:
    def __init__(self):
        self.trait_map = {
            1: {'A': 0.90, 'D': 0.20, 'C': 0.20, 'S': 0.30, 'T': 0.10, 'P': 0.20},
            2: {'A': 0.30, 'D': 0.70, 'C': 0.40, 'S': 0.20, 'T': 0.80, 'P': 0.30},
            3: {'A': 0.70, 'D': 0.30, 'C': 0.80, 'S': 0.50, 'T': 0.60, 'P': 0.40},
            4: {'A': 0.30, 'D': 0.80, 'C': 0.30, 'S': 0.20, 'T': 0.60, 'P': 0.50},
            5: {'A': 0.70, 'D': 0.20, 'C': 0.60, 'S': 0.90, 'T': 0.30, 'P': 0.30},
            6: {'A': 0.50, 'D': 0.60, 'C': 0.60, 'S': 0.40, 'T': 0.80, 'P': 0.60},
            7: {'A': 0.40, 'D': 0.60, 'C': 0.70, 'S': 0.30, 'T': 0.40, 'P': 0.30},
            8: {'A': 0.80, 'D': 0.50, 'C': 0.40, 'S': 0.40, 'T': 0.50, 'P': 0.90},
            9: {'A': 0.60, 'D': 0.50, 'C': 0.70, 'S': 0.50, 'T': 0.70, 'P': 0.60},
            11: {'A': 0.60, 'D': 0.40, 'C': 0.90, 'S': 0.60, 'T': 0.70, 'P': 0.50},
            22: {'A': 0.70, 'D': 0.60, 'C': 0.80, 'S': 0.50, 'T': 0.80, 'P': 0.80}
        }
        self.day_tendencies = {
            1: 0.85, 2: 0.40, 3: 0.75, 4: 0.30, 5: 0.80,
            6: 0.60, 7: 0.35, 8: 0.80, 9: 0.70
        }
        self.number_meanings = {
            1: {"en": "Leadership, independence, winning drive", "ar": "Ø§Ù„Ù‚ÙŠØ§Ø¯Ø©ØŒ Ø§Ù„Ø§Ø³ØªÙ‚Ù„Ø§Ù„ÙŠØ©ØŒ Ø¯Ø§ÙØ¹ Ø§Ù„ÙÙˆØ²"},
            2: {"en": "Balance, cooperation, teamwork", "ar": "Ø§Ù„ØªÙˆØ§Ø²Ù†ØŒ Ø§Ù„ØªØ¹Ø§ÙˆÙ†ØŒ Ø§Ù„Ø¹Ù…Ù„ Ø§Ù„Ø¬Ù…Ø§Ø¹ÙŠ"},
            3: {"en": "Creativity, joy, entertaining play", "ar": "Ø§Ù„Ø¥Ø¨Ø¯Ø§Ø¹ØŒ Ø§Ù„ÙØ±Ø­ØŒ Ø§Ù„Ù„Ø¹Ø¨ Ø§Ù„Ù…Ù…ØªØ¹"},
            4: {"en": "Organization, discipline, defensive stability", "ar": "Ø§Ù„ØªÙ†Ø¸ÙŠÙ…ØŒ Ø§Ù„Ø§Ù†Ø¶Ø¨Ø§Ø·ØŒ Ø§Ù„Ø«Ø¨Ø§Øª Ø§Ù„Ø¯ÙØ§Ø¹ÙŠ"},
            5: {"en": "Speed, change, surprises, unpredictability", "ar": "Ø§Ù„Ø³Ø±Ø¹Ø©ØŒ Ø§Ù„ØªØºÙŠÙŠØ±ØŒ Ø§Ù„Ù…ÙØ§Ø¬Ø¢ØªØŒ Ø¹Ø¯Ù… Ø§Ù„Ù‚Ø§Ø¨Ù„ÙŠØ© Ù„Ù„ØªÙ†Ø¨Ø¤"},
            6: {"en": "Harmony, responsibility, balance", "ar": "Ø§Ù„Ø§Ù†Ø³Ø¬Ø§Ù…ØŒ Ø§Ù„Ù…Ø³Ø¤ÙˆÙ„ÙŠØ©ØŒ Ø§Ù„ØªÙˆØ§Ø²Ù†"},
            7: {"en": "Analysis, tactics, careful play", "ar": "Ø§Ù„ØªØ­Ù„ÙŠÙ„ØŒ Ø§Ù„ØªÙƒØªÙŠÙƒØŒ Ø§Ù„Ù„Ø¹Ø¨ Ø§Ù„Ø­Ø°Ø±"},
            8: {"en": "Power, ambition, physical dominance", "ar": "Ø§Ù„Ù‚ÙˆØ©ØŒ Ø§Ù„Ø·Ù…ÙˆØ­ØŒ Ø§Ù„Ø³ÙŠØ·Ø±Ø© Ø§Ù„Ø¨Ø¯Ù†ÙŠØ©"},
            9: {"en": "Completion, fighting spirit, determination", "ar": "Ø§Ù„Ø¥Ù†Ø¬Ø§Ø²ØŒ Ø§Ù„Ø±ÙˆØ­ Ø§Ù„Ù‚ØªØ§Ù„ÙŠØ©ØŒ Ø§Ù„Ø¥ØµØ±Ø§Ø±"},
            11: {"en": "Intuition, inspiration, special brilliance (Master)", "ar": "Ø§Ù„Ø­Ø¯Ø³ØŒ Ø§Ù„Ø¥Ù„Ù‡Ø§Ù…ØŒ Ø§Ù„Ø¥Ø´Ø±Ø§Ù‚Ø© Ø§Ù„Ø®Ø§ØµØ© (Ù…Ø§Ø³ØªØ±)"},
            22: {"en": "Master Builder, great achievement potential", "ar": "Ø§Ù„Ø¨Ù†Ø§Ø¡ Ø§Ù„Ø¹Ø¸ÙŠÙ…ØŒ Ø¥Ù…ÙƒØ§Ù†ÙŠØ© Ø§Ù„Ø¥Ù†Ø¬Ø§Ø² Ø§Ù„ÙƒØ¨ÙŠØ±"}
        }
    
    def get_detailed_number_analysis(self, number, position):
        core_analysis = {
            1: {"ar": "Ø·Ø§Ù‚Ø© Ù‚ÙŠØ§Ø¯ÙŠØ© ÙØ±Ø¯ÙŠØ©. Ø§Ù„ÙØ±ÙŠÙ‚ ÙŠØ¹ØªÙ…Ø¯ Ø¹Ù„Ù‰ Ù†Ø¬Ù… Ø£Ùˆ Ù†Ù‡Ø¬ ØªÙƒØªÙŠÙƒÙŠ ÙˆØ§Ø­Ø¯. Ù‚Ø¯ ÙŠÙƒÙˆÙ† Ø£Ù†Ø§Ù†ÙŠØ§Ù‹.",
                "en": "Individual leadership energy. Team relies on star or single tactical approach. Can be selfish."},
            2: {"ar": "Ø·Ø§Ù‚Ø© Ø¬Ù…Ø§Ø¹ÙŠØ©ØŒ ØªØ¹Ø§ÙˆÙ†ÙŠØ©. Ø§Ù„Ù‚ÙˆØ© ØªØ£ØªÙŠ Ù…Ù† Ø§Ù„Ù„Ø¹Ø¨ Ø§Ù„Ø¬Ù…Ø§Ø¹ÙŠ Ù„Ø§ Ø§Ù„Ø£ÙØ±Ø§Ø¯.",
                "en": "Collective, cooperative energy. Strength comes from teamwork not individuals."},
            3: {"ar": "Ø·Ø§Ù‚Ø© Ø¥Ø¨Ø¯Ø§Ø¹ ÙˆØ­Ø±ÙƒØ©. ÙØ±ÙŠÙ‚ Ù‡Ø¬ÙˆÙ…ÙŠ Ù…Ø±Ù† ÙˆÙ…Ø¨Ø¯Ø¹.",
                "en": "Creative and movement energy. Flexible, creative attacking team."},
            4: {"ar": "Ø·Ø§Ù‚Ø© ØªÙ†Ø¸ÙŠÙ… ÙˆØ§Ù†Ø¶Ø¨Ø§Ø·. Ø¨Ù†Ø§Ø¡ Ø¹Ù„Ù‰ Ø§Ù„Ø¹Ù…Ù„ Ø§Ù„Ø¬Ø§Ø¯ Ø£ÙƒØ«Ø± Ù…Ù† Ø§Ù„Ø¥Ø¨Ø¯Ø§Ø¹. Ù‚Ø¯ ÙŠØ³Ø¨Ø¨ Ø¨Ø·Ø¡.",
                "en": "Organization and discipline. Built on hard work more than creativity. Can cause slowness."},
            5: {"ar": "Ø·Ø§Ù‚Ø© Ø³Ø±Ø¹Ø© ÙˆØªÙƒÙŠÙ. Ø£Ø³Ù„ÙˆØ¨ Ø³Ø±ÙŠØ¹ Ù…Ø¹ ØªØºÙŠÙŠØ±Ø§Øª Ù…Ø³ØªÙ…Ø±Ø©.",
                "en": "Speed and adaptability. Fast style with constant changes."},
            6: {"ar": "Ø·Ø§Ù‚Ø© Ù…Ø³Ø¤ÙˆÙ„ÙŠØ© ÙˆØ§Ù†Ø³Ø¬Ø§Ù… ÙˆØªÙˆØ§Ø²Ù†. ÙØ±ÙŠÙ‚ Ø¹Ø§Ø¦Ù„ÙŠ.",
                "en": "Responsibility, harmony and balance. Family-like team."},
            7: {"ar": "Ø·Ø§Ù‚Ø© Ø­ÙƒÙ…Ø© ÙˆØªÙƒØªÙŠÙƒ. Ù…Ù†Ù‡Ø¬ ØªØ­Ù„ÙŠÙ„ÙŠ ÙˆØ­Ø°Ø±.",
                "en": "Wisdom and tactics. Analytical and cautious approach."},
            8: {"ar": "Ø·Ø§Ù‚Ø© Ù‚ÙˆØ© ÙˆØ·Ù…ÙˆØ­. ÙØ±ÙŠÙ‚ Ø¨Ø¯Ù†ÙŠ Ù‚ÙˆÙŠØŒ Ù„Ø¹Ø¨ Ù…Ø§Ø¯ÙŠ ÙˆÙˆØ§Ù‚Ø¹ÙŠ.",
                "en": "Power and ambition. Physically strong team, material realistic play."},
            9: {"ar": "Ø·Ø§Ù‚Ø© Ø¥Ù†Ø¬Ø§Ø² ÙˆØ±ÙˆØ­ Ù‚ØªØ§Ù„ÙŠØ©. Ø¥ØµØ±Ø§Ø± Ù„Ù„Ù†Ù‡Ø§ÙŠØ©.",
                "en": "Completion and fighting spirit. Determination to the end."},
            10: {"ar": "Ø¨Ø¯Ø§ÙŠØ© Ø¬Ø¯ÙŠØ¯Ø© ÙˆÙ‚ÙˆØ© ÙØ±Ø¯ÙŠØ© (1+0=1). Ø·Ø§Ù‚Ø© Ù‚ÙŠØ§Ø¯ÙŠØ©ØŒ Ù„ÙƒÙ† Ù‚Ø¯ ØªÙƒÙˆÙ† Ø£Ù†Ø§Ù†ÙŠØ©.",
                 "en": "New beginning and individual power (1+0=1). Leadership energy, but can be selfish."},
            11: {"ar": "Ù…Ø§Ø³ØªØ± Ù†Ù…Ø¨Ø± - Ø·Ø§Ù‚Ø© Ø¥Ù„Ù‡Ø§Ù… ÙˆØ­Ø¯Ø³ Ù‚ÙˆÙŠ. Ø¥Ø´Ø±Ø§Ù‚Ø© Ø®Ø§ØµØ© ÙˆÙ‚ÙˆØ© Ø±ÙˆØ­ÙŠØ©.",
                 "en": "Master Number - Inspiration and strong intuition. Special brilliance and spiritual power."},
            15: {"ar": "15 (1+5=6) → Ù…Ø³Ø¤ÙˆÙ„ÙŠØ© ÙˆØ§Ù†Ø³Ø¬Ø§Ù…ØŒ Ù„ÙƒÙ† ÙÙŠÙ‡ Ø¬Ø§Ø°Ø¨ÙŠØ© ÙˆØ¥Ø¨Ø¯Ø§Ø¹ Ù…Ø¹ Ø§Ø­ØªÙ…Ø§Ù„ ØªØ´ØªØª.",
                 "en": "15 (1+5=6) → Responsibility and harmony, but with attraction and creativity plus possible distraction."},
            22: {"ar": "Ù…Ø§Ø³ØªØ± Ù†Ù…Ø¨Ø± - Ø§Ù„Ø¨Ù†Ø§Ø¡ Ø§Ù„Ø¹Ø¸ÙŠÙ…. Ø¯Ø§ÙØ¹ Ø¶Ø®Ù… Ù„ØªØ­Ù‚ÙŠÙ‚ Ø´ÙŠØ¡ ÙƒØ¨ÙŠØ±. Ø§Ù„Ø·Ø§Ù‚Ø© Ø«Ù‚ÙŠÙ„Ø©.",
                 "en": "Master Number - Master Builder. Huge drive to achieve something great. Heavy energy."}
        }
        soul_analysis = {
            1: {"ar": "Ø¯Ø§ÙØ¹ Ø¯Ø§Ø®Ù„ÙŠ Ù„Ù„ÙÙˆØ² ÙˆØ§Ù„Ù‚ÙŠØ§Ø¯Ø©. ÙŠØ±ÙŠØ¯ Ø£Ù† ÙŠÙƒÙˆÙ† Ø±Ù‚Ù… ÙˆØ§Ø­Ø¯.",
                "en": "Inner drive to win and lead. Wants to be number one."},
            2: {"ar": "Ø¯Ø§ÙØ¹ Ù„Ù„ØªØ¹Ø§ÙˆÙ† ÙˆØ§Ù„Ø§Ù†Ø³Ø¬Ø§Ù…. ÙŠÙ‚Ø¯Ø± Ø§Ù„Ø¹Ù…Ù„ Ø§Ù„Ø¬Ù…Ø§Ø¹ÙŠ.",
                "en": "Drive for cooperation and harmony. Values teamwork."},
            3: {"ar": "Ø¯Ø§ÙØ¹ Ù„Ù„ÙØ±Ø­ ÙˆØ§Ù„Ø¥Ø¨Ø¯Ø§Ø¹ ÙˆØ§Ù„Ù„Ø¹Ø¨ Ø§Ù„Ù…Ù…ØªØ¹. Ø§Ù„Ø±ÙˆØ­ ØªØ¨Ø­Ø« Ø¹Ù† Ø§Ù„ØªØ¹Ø¨ÙŠØ± ÙˆØ§Ù„Ø­Ø±ÙŠØ©.",
                "en": "Drive for joy, creativity and fun play. Soul seeks expression and freedom."},
            4: {"ar": "Ø¯Ø§ÙØ¹ Ù„Ù„Ù†Ø¸Ø§Ù… ÙˆØ§Ù„Ø§Ù†Ø¶Ø¨Ø§Ø· ÙˆØ§Ù„Ø§Ø³ØªÙ‚Ø±Ø§Ø±.",
                "en": "Drive for order, discipline and stability."},
            5: {"ar": "Ø±ÙˆØ­ Ø¯Ø§Ø®Ù„ÙŠØ© Ø³Ø±ÙŠØ¹Ø© ÙˆÙ…ÙØ§Ø¬Ø¦Ø©. Ø¯Ø§ÙØ¹ Ù„Ù„Ø­Ø±ÙŠØ© ÙˆØ§Ù„Ù…ØºØ§Ù…Ø±Ø©.",
                "en": "Fast inner spirit with surprises. Drive for freedom and adventure."},
            6: {"ar": "Ø¯Ø§ÙØ¹ Ù„Ù„ØªÙˆØ§Ø²Ù† ÙˆØ§Ù„Ù…Ø³Ø¤ÙˆÙ„ÙŠØ© ÙˆØ§Ù„Ø§Ù†Ø³Ø¬Ø§Ù….",
                "en": "Drive for balance, responsibility and harmony."},
            7: {"ar": "Ø¯Ø§ÙØ¹ ØªØ­Ù„ÙŠÙ„ÙŠØŒ ØªÙƒØªÙŠÙƒÙŠØŒ ØªØ±ÙƒÙŠØ² Ø¹Ø§Ù„ÙŠ.",
                "en": "Analytical drive, tactical, high focus."},
            8: {"ar": "Ø¯Ø§ÙØ¹ Ù„Ù„Ù†Ø¬Ø§Ø­ ÙˆØ§Ù„Ø¥Ù†Ø¬Ø§Ø² Ø§Ù„Ù…Ø§Ø¯ÙŠ. Ù…Ø¯ÙÙˆØ¹ Ø¨Ø§Ù„Ù‚ÙˆØ©.",
                "en": "Drive for success and material achievement. Driven by power."},
            9: {"ar": "Ø¯Ø§ÙØ¹ Ù„Ù„Ø¥Ù†Ø¬Ø§Ø² Ø§Ù„ÙƒØ§Ù…Ù„ ÙˆØ§Ù„Ø´Ù…ÙˆÙ„ÙŠØ©.",
                "en": "Drive for complete achievement and totality."},
            11: {"ar": "Ù…Ø§Ø³ØªØ± Ù†Ù…Ø¨Ø± - Ø¯Ø§ÙØ¹ Ø¥Ù„Ù‡Ø§Ù…ÙŠ Ù‚ÙˆÙŠ. Ù…Ø¯ÙÙˆØ¹ Ø±ÙˆØ­ÙŠØ§Ù‹. Ù‚Ø¯ ÙŠØ®Ù„Ù‚ ØªÙˆØªØ± Ø¯Ø§Ø®Ù„ÙŠ.",
                 "en": "Master Number - Strong inspirational drive. Spiritually motivated. Can create internal tension."},
            22: {"ar": "Ù…Ø§Ø³ØªØ± Ù†Ù…Ø¨Ø± - Ø¯Ø§ÙØ¹ Ø¶Ø®Ù… Ù„Ø¨Ù†Ø§Ø¡ Ø´ÙŠØ¡ Ø¹Ø¸ÙŠÙ…. Ø·Ù…ÙˆØ­ ÙƒØ¨ÙŠØ±.",
                 "en": "Master Number - Huge drive to build something great. Big ambition."}
        }
        outer_analysis = {
            1: {"ar": "ÙŠØ¸Ù‡Ø± Ø¨Ù‡Ø¬ÙˆÙ… Ù…Ø¨Ø§Ø´Ø± ÙˆØ±ØºØ¨Ø© ÙˆØ§Ø¶Ø­Ø© ÙÙŠ Ø§Ù„ÙÙˆØ². Ø£Ø³Ù„ÙˆØ¨ ÙØ±Ø¯ÙŠ Ù‚ÙŠØ§Ø¯ÙŠ.",
                "en": "Shows direct attack and clear desire to win. Individual leadership style."},
            2: {"ar": "ÙŠØ¸Ù‡Ø± Ø¨ØµÙˆØ±Ø© Ø¬Ù…Ø§Ø¹ÙŠØ©. ÙŠØ¹ØªÙ…Ø¯ Ø¹Ù„Ù‰ Ø§Ù„ØªØ¹Ø§ÙˆÙ† ÙˆØ§Ù„ØªÙˆØ§Ø²Ù†.",
                "en": "Shows collective image. Relies on cooperation and balance."},
            3: {"ar": "ÙŠØ¸Ù‡Ø± Ø¨Ø¥Ø¨Ø¯Ø§Ø¹ ÙˆØ­ÙŠÙˆÙŠØ© ÙˆØ®ÙØ©. ÙŠØ¹Ø·ÙŠ ØµÙˆØ±Ø© Ù…Ù…ØªØ¹Ø©. Ù„Ø¹Ø¨ Ø³Ø±ÙŠØ¹ ÙˆØ­Ø±.",
                "en": "Shows creativity, vitality and lightness. Gives entertaining image. Fast free play."},
            4: {"ar": "ÙŠØ¸Ù‡Ø± Ù…Ù†Ø¸Ù… ÙˆØ¯ÙØ§Ø¹ÙŠ. Ø£Ø³Ù„ÙˆØ¨ Ù…Ù‡ÙŠÙƒÙ„ Ù…Ù†Ø¶Ø¨Ø·.",
                "en": "Shows organized and defensive. Structured disciplined style."},
            5: {"ar": "ÙŠØ¸Ù‡Ø± Ø¨Ø³Ø±Ø¹Ø© ÙˆÙ…ÙØ§Ø¬Ø¢Øª. Ù„Ø¹Ø¨ Ù…ØªÙ‚Ù„Ø¨ ÙˆØ³Ø±ÙŠØ¹.",
                "en": "Shows speed and surprises. Changeable fast play."},
            6: {"ar": "ÙŠØ¸Ù‡Ø± Ø¨ØªÙˆØ§Ø²Ù† ÙˆÙ…Ø³Ø¤ÙˆÙ„ÙŠØ©. ØªØ±ÙƒÙŠØ² Ù…ØªØ³Ø§ÙˆÙ Ø¹Ù„Ù‰ Ø§Ù„Ù‡Ø¬ÙˆÙ… ÙˆØ§Ù„Ø¯ÙØ§Ø¹.",
                "en": "Shows balance and responsibility. Equal focus on attack and defense."},
            7: {"ar": "ÙŠØ¸Ù‡Ø± Ø£Ø³Ù„ÙˆØ¨ ØªØ­Ù„ÙŠÙ„ÙŠ ÙˆØªÙƒØªÙŠÙƒÙŠ. Ø­Ø±ÙƒØ§Øª Ù…Ø­Ø³ÙˆØ¨Ø©.",
                "en": "Shows analytical tactical style. Calculated moves."},
            8: {"ar": "ÙŠØ¸Ù‡Ø± Ø£Ø³Ù„ÙˆØ¨ Ù‚ÙˆÙŠ Ø¨Ø¯Ù†ÙŠ Ù…Ø³ÙŠØ·Ø±. ÙØ±Ø¶ Ø§Ù„Ù‚ÙˆØ©.",
                "en": "Shows powerful physical dominating style. Imposing force."},
            9: {"ar": "ÙŠØ¸Ù‡Ø± Ø£Ø³Ù„ÙˆØ¨ Ø´Ø§Ù…Ù„ ÙˆÙ…ØªÙƒØ§Ù…Ù„. ÙŠØºØ·ÙŠ ÙƒÙ„ Ø§Ù„Ø¬ÙˆØ§Ù†Ø¨.",
                "en": "Shows complete comprehensive style. Covers all aspects."},
            11: {"ar": "Ù…Ø§Ø³ØªØ± Ù†Ù…Ø¨Ø± - ÙŠØ¸Ù‡Ø± Ø¨Ø£Ø³Ù„ÙˆØ¨ Ø­Ø¯Ø³ÙŠ Ù…Ù„Ù‡Ù…. Ù„Ø­Ø¸Ø§Øª Ø¹Ø¨Ù‚Ø±ÙŠØ© ØºÙŠØ± Ù…ØªÙˆÙ‚Ø¹Ø©.",
                 "en": "Master Number - Shows intuitive inspired style. Unpredictable genius moments."},
            22: {"ar": "Ù…Ø§Ø³ØªØ± Ù†Ù…Ø¨Ø± - ÙŠØ¸Ù‡Ø± Ø£Ø³Ù„ÙˆØ¨ Ù…ØªÙ‚Ù† Ø£Ø³Ø·ÙˆØ±ÙŠ. Ù…Ø³ØªÙˆÙ‰ Ø£Ø¯Ø§Ø¡ Ø¹Ø§Ù„Ù Ø¬Ø¯Ø§Ù‹.",
                 "en": "Master Number - Shows masterful legendary style. Very high performance level."}
        }
        if position == 'core':
            return core_analysis.get(number, {"ar": "ØºÙŠØ± Ù…Ø¹Ø±ÙˆÙ", "en": "Unknown"})
        elif position == 'soul':
            return soul_analysis.get(number, {"ar": "ØºÙŠØ± Ù…Ø¹Ø±ÙˆÙ", "en": "Unknown"})
        elif position == 'outer':
            return outer_analysis.get(number, {"ar": "ØºÙŠØ± Ù…Ø¹Ø±ÙˆÙ", "en": "Unknown"})
        return {"ar": "ØºÙŠØ± Ù…Ø¹-known", "en": "Unknown"}
    
    def analyze_alignment_with_cosmic(self, team_nums, day_vib, time_vib):
        def reduce(n):
            if n in [11, 22, 33]:
                return n
            while n > 9:
                n = sum(int(d) for d in str(n))
            return n
        core, soul, outer = team_nums
        core = reduce(core)
        soul = reduce(soul)
        outer = reduce(outer)
        alignment_quality = {
            'matches': [],
            'conflicts': [],
            'score': 0
        }
        if soul == time_vib:
            alignment_quality['matches'].append(f"Soul {soul} = Time {time_vib} (perfect internal alignment)")
            alignment_quality['score'] += 2
        elif abs(soul - time_vib) <= 2:
            alignment_quality['matches'].append(f"Soul {soul} â‰ˆ Time {time_vib} (good internal alignment)")
            alignment_quality['score'] += 1
        else:
            alignment_quality['conflicts'].append(f"Soul {soul} â‰  Time {time_vib} (internal conflict)")
            alignment_quality['score'] -= 1
        if outer == day_vib:
            alignment_quality['matches'].append(f"Outer {outer} = Day {day_vib} (perfect external alignment)")
            alignment_quality['score'] += 2
        elif abs(outer - day_vib) <= 2:
            alignment_quality['matches'].append(f"Outer {outer} â‰ˆ Day {day_vib} (good external alignment)")
            alignment_quality['score'] += 1
        else:
            alignment_quality['conflicts'].append(f"Outer {outer} â‰  Day {day_vib} (external conflict)")
            alignment_quality['score'] -= 1
        if day_vib == 3:
            if outer in [1, 3, 5]:
                alignment_quality['matches'].append(f"Outer {outer} matches creative day energy")
                alignment_quality['score'] += 1
            elif outer in [4, 7]:
                alignment_quality['conflicts'].append(f"Outer {outer} too slow/defensive for creative day")
                alignment_quality['score'] -= 1
        if time_vib == 5:
            if outer in [5, 1, 3]:
                alignment_quality['matches'].append(f"Outer {outer} matches fast time energy")
                alignment_quality['score'] += 1
            elif outer in [4, 7, 2]:
                alignment_quality['conflicts'].append(f"Outer {outer} too slow/organized for surprising time")
                alignment_quality['score'] -= 1
        return alignment_quality
    
    def calculate_composite_traits(self, core, soul, outer):
        def reduce_number(n):
            if n in [11, 22, 33]:
                return n
            while n > 9:
                n = sum(int(d) for d in str(n))
            return n
        core = reduce_number(core)
        soul = reduce_number(soul)
        outer = reduce_number(outer)
        core_traits = self.trait_map.get(core, self.trait_map[1])
        soul_traits = self.trait_map.get(soul, self.trait_map[1])
        outer_traits = self.trait_map.get(outer, self.trait_map[1])
        composite = {}
        for trait in ['A', 'D', 'C', 'S', 'T', 'P']:
            composite[trait] = (
                0.5 * outer_traits[trait] +
                0.3 * soul_traits[trait] +
                0.2 * core_traits[trait]
            )
        return composite
    
    def calculate_alignment(self, team_offense, day_vib, time_vib):
        day_tendency = self.day_tendencies.get(day_vib, 0.50)
        time_tendency = self.day_tendencies.get(time_vib, 0.50)
        day_align = 1 - abs(team_offense - day_tendency)
        time_align = 1 - abs(team_offense - time_tendency)
        return day_align, time_align
    
    def calculate_match_score(self, composite, day_align, time_align, physical):
        offense = composite['A']
        defense = composite['D']
        score = (
            0.45 * offense +
            0.20 * ((day_align + time_align) / 2) +
            0.20 * (1 - defense) +
            0.15 * physical
        )
        return score
    
    def analyze_match(self, team1_nums, team2_nums, date_str, time_str):
        day, month, year = map(int, date_str.split('-'))
        hour, minute = map(int, time_str.split(':'))
        date_sum = day + month + year
        day_vib = sum(int(d) for d in str(date_sum))
        while day_vib > 9:
            day_vib = sum(int(d) for d in str(day_vib))
        time_sum = hour + minute
        time_vib = sum(int(d) for d in str(time_sum))
        while time_vib > 9 and time_vib not in [11, 22]:
            time_vib = sum(int(d) for d in str(time_vib))
        team1_composite = self.calculate_composite_traits(*team1_nums)
        team1_day_align, team1_time_align = self.calculate_alignment(
            team1_composite['A'], day_vib, time_vib
        )
        team1_score = self.calculate_match_score(
            team1_composite, team1_day_align, team1_time_align, team1_composite['P']
        )
        team2_composite = self.calculate_composite_traits(*team2_nums)
        team2_day_align, team2_time_align = self.calculate_alignment(
            team2_composite['A'], day_vib, time_vib
        )
        team2_score = self.calculate_match_score(
            team2_composite, team2_day_align, team2_time_align, team2_composite['P']
        )
        team1_cosmic_align = self.analyze_alignment_with_cosmic(team1_nums, day_vib, time_vib)
        team2_cosmic_align = self.analyze_alignment_with_cosmic(team2_nums, day_vib, time_vib)
        score_diff = abs(team1_score - team2_score)
        if score_diff < 0.05:
            winner = 'Draw'
        elif team1_score > team2_score:
            winner = 'Team 1'
        else:
            winner = 'Team 2'
        return {
            'day_vibration': day_vib,
            'time_vibration': time_vib,
            'date_calculation': f"{day}+{month}+{year}={date_sum} → {day_vib}",
            'time_calculation': f"{hour}+{minute}={time_sum} → {time_vib}",
            'team1': {
                'composite': team1_composite,
                'day_align': team1_day_align,
                'time_align': team1_time_align,
                'score': team1_score,
                'original_nums': team1_nums,
                'cosmic_alignment': team1_cosmic_align
            },
            'team2': {
                'composite': team2_composite,
                'day_align': team2_day_align,
                'time_align': team2_time_align,
                'score': team2_score,
                'original_nums': team2_nums,
                'cosmic_alignment': team2_cosmic_align
            },
            'winner': winner,
            'confidence': min(95, max(60, int((score_diff * 100) + 70)))
        }

# ============= PREDICTION LOGIC FUNCTIONS =============
def predict_outcome_weighted_vote(row):
    """Weighted Vote Prediction Logic"""
    fs1 = row['CO_R_DT_R_TEAM1FS']
    fs2 = row['CO_R_DT_R_TEAM2FS']
    fscrt1 = row['CO_R_DT_R_TEAM1_FSCRT1']
    fscrt2 = row['CO_R_DT_R_TEAM2_FSCRT2']
    # Determine outcomes based on FS
    if fs1 > fs2:
        outcome_fs = 'H'  # Home win
    elif fs2 > fs1:
        outcome_fs = 'A'  # Away win
    else:
        outcome_fs = 'D'  # Draw
    # Determine outcomes based on FSCRT
    if fscrt1 > fscrt2:
        outcome_fscrt = 'H'
    elif fscrt2 > fscrt1:
        outcome_fscrt = 'A'
    else:
        outcome_fscrt = 'D'
    # Check for agreement
    if outcome_fs == outcome_fscrt:
        # If they agree, use that outcome
        return outcome_fs
    else:
        # If they disagree, use the metric with the larger relative difference
        rel_diff_fs = abs(fs1 - fs2) / max(fs1, fs2) if max(fs1, fs2) != 0 else 0
        rel_diff_fscrt = abs(fscrt1 - fscrt2) / max(fscrt1, fscrt2) if max(fscrt1, fscrt2) != 0 else 0
        if rel_diff_fs > rel_diff_fscrt:
            return outcome_fs
        else:
            return outcome_fscrt

def predict_outcome_agreement(row):
    """Agreement-Based Prediction Logic"""
    fs1 = row['CO_R_DT_R_TEAM1FS']
    fs2 = row['CO_R_DT_R_TEAM2FS']
    fscrt1 = row['CO_R_DT_R_TEAM1_FSCRT1']
    fscrt2 = row['CO_R_DT_R_TEAM2_FSCRT2']
    # Determine outcomes based on FS
    if fs1 > fs2:
        outcome_fs = 'H'
    elif fs2 > fs1:
        outcome_fs = 'A'
    else:
        outcome_fs = 'D'
    # Determine outcomes based on FSCRT
    if fscrt1 > fscrt2:
        outcome_fscrt = 'H'
    elif fscrt2 > fscrt1:
        outcome_fscrt = 'A'
    else:
        outcome_fscrt = 'D'
    # Check for agreement
    if outcome_fs == outcome_fscrt:
        return outcome_fs  # Return agreed outcome
    else:
        return 'NO_PRED'  # No prediction if they disagree

# ============= MYSTIC FOOTBALL ORACLE CLASS =============
class MysticFootballOracle:
    def __init__(self):
        self.sacred_numbers = {
            1: {"power": "Leadership", "energy": "Dominance", "element": "Fire"},
            2: {"power": "Balance", "energy": "Harmony", "element": "Water"},
            3: {"power": "Creation", "energy": "Growth", "element": "Air"},
            4: {"power": "Stability", "energy": "Foundation", "element": "Earth"},
            5: {"power": "Change", "energy": "Adventure", "element": "Spirit"},
            6: {"power": "Love", "energy": "Nurturing", "element": "Venus"},
            7: {"power": "Wisdom", "energy": "Mysticism", "element": "Neptune"},
            8: {"power": "Success", "energy": "Material", "element": "Saturn"},
            9: {"power": "Completion", "energy": "Universal", "element": "Mars"},
            11: {"power": "Intuition", "energy": "Enlightenment", "element": "Master"},
            22: {"power": "Master Builder", "energy": "Manifestation", "element": "Master"}
        }
        self.vibrational_predictions = {
            1: "Dominant Victory - Leadership Energy Prevails",
            2: "Balanced Draw - Harmony in Competition", 
            3: "Creative Goals - Multiple Scorers",
            4: "Defensive Stability - Under 2.5 Goals",
            5: "Chaotic Change - Over 3.5 Goals",
            6: "Loving Game - Both Teams Score",
            7: "Mystical Events - Unexpected Outcome",
            8: "Material Success - Profitable Match",
            9: "Complete Performance - Total Domination",
            10: "New Cycle - Fresh Energy",
            11: "Intuitive Victory - Underdog Wins",
            12: "Time Completion - 90th Minute Goal",
            13: "Transformation - Game Changer",
            14: "Freedom Expression - Open Play",
            15: "Magnetic Draw - Crowd Pleaser",
            16: "Tower Moment - Dramatic Turn",
            17: "Star Alignment - Perfect Performance",
            18: "Moon Illusion - Deceptive Scoreline",
            19: "Sun Victory - Clear Winner",
            20: "Judgment Day - VAR Decision",
            21: "World Harmony - Beautiful Game",
            22: "Master Performance - Legendary Match"
        }
        self.letter_vibrations = {
            'A': 1, 'B': 2, 'C': 3, 'D': 4, 'E': 5, 'F': 6, 'G': 7, 'H': 8, 'I': 9,
            'J': 1, 'K': 2, 'L': 3, 'M': 4, 'N': 5, 'O': 6, 'P': 7, 'Q': 8, 'R': 9,
            'S': 1, 'T': 2, 'U': 3, 'V': 4, 'W': 5, 'X': 6, 'Y': 7, 'Z': 8
        }
    
    def calculate_name_vibration(self, name):
        name = name.upper().replace(" ", "")
        primary = sum(self.letter_vibrations.get(char, 0) for char in name)
        while primary > 22 and primary not in [11, 22, 33]:
            primary = sum(int(digit) for digit in str(primary))
        return primary
    
    def calculate_vowel_power(self, name):
        vowels = "AEIOU"
        vowel_sum = sum(self.letter_vibrations[char] for char in name.upper() if char in vowels)
        while vowel_sum > 9 and vowel_sum not in [11, 22]:
            vowel_sum = sum(int(digit) for digit in str(vowel_sum))
        return vowel_sum
    
    def calculate_consonant_power(self, name):
        vowels = "AEIOU"
        consonant_sum = sum(self.letter_vibrations[char] for char in name.upper() 
                           if char.isalpha() and char not in vowels)
        while consonant_sum > 9 and consonant_sum not in [11, 22]:
            consonant_sum = sum(int(digit) for digit in str(consonant_sum))
        return consonant_sum
    
    def get_cosmic_timing(self, use_current_date=True):
        if use_current_date:
            now = datetime.now()
        else:
            now = datetime(2024, 1, 1)
        day_vibration = now.day
        while day_vibration > 9:
            day_vibration = sum(int(d) for d in str(day_vibration))
        month_vibration = now.month
        while month_vibration > 9:
            month_vibration = sum(int(d) for d in str(month_vibration))
        year_vibration = now.year
        while year_vibration > 9:
            year_vibration = sum(int(d) for d in str(year_vibration))
        universal_day = day_vibration + month_vibration + year_vibration
        while universal_day > 9 and universal_day not in [11, 22]:
            universal_day = sum(int(d) for d in str(universal_day))
        return {
            'day': day_vibration,
            'month': month_vibration, 
            'year': year_vibration,
            'universal': universal_day
        }
    
    def calculate_golden_ratio_influence(self, team1_vib, team2_vib):
        phi = 1.618033988749
        ratio = max(team1_vib, team2_vib) / max(min(team1_vib, team2_vib), 1)
        if abs(ratio - phi) < 0.1:
            return "GOLDEN HARMONY", 1.0
        elif ratio > phi:
            return "IMBALANCED POWER", 0.7
        else:
            return "STABLE FOUNDATION", 0.8
    
    def analyze_name_compatibility(self, team1, team2):
        team1_vib = self.calculate_name_vibration(team1)
        team2_vib = self.calculate_name_vibration(team2)
        team1_soul = self.calculate_vowel_power(team1)
        team2_soul = self.calculate_vowel_power(team2)
        team1_outer = self.calculate_consonant_power(team1)
        team2_outer = self.calculate_consonant_power(team2)
        return {
            'team1': {'core': team1_vib, 'soul': team1_soul, 'outer': team1_outer},
            'team2': {'core': team2_vib, 'soul': team2_soul, 'outer': team2_outer}
        }
    
    def divine_prediction_algorithm(self, team1, team2, round_num=1, cosmic_seed=None, use_current_date=False):
        compatibility = self.analyze_name_compatibility(team1, team2)
        team1_power = compatibility['team1']
        team2_power = compatibility['team2']
        cosmic = self.get_cosmic_timing(use_current_date)
        harmony_type, harmony_strength = self.calculate_golden_ratio_influence(
            team1_power['core'], team2_power['core']
        )
        primary_force = (team1_power['core'] + team2_power['core'] + cosmic['universal']) % 22 + 1
        soul_battle = abs(team1_power['soul'] - team2_power['soul'])
        outer_clash = abs(team1_power['outer'] - team2_power['outer'])
        round_energy = round_num % 9 + 1
        stable_time = abs(hash(f"{team1}{team2}{round_num}")) % 1000
        if cosmic_seed:
            seed_vib = self.calculate_name_vibration(str(cosmic_seed))
        else:
            seed_vib = 0
        final_vibration = (
            primary_force * 3 +
            soul_battle * 2 +
            outer_clash +
            round_energy +
            (stable_time % 22) +
            seed_vib
        ) % len(self.vibrational_predictions) + 1
        return {
            'prediction_id': final_vibration,
            'team1_analysis': team1_power,
            'team2_analysis': team2_power,
            'cosmic_forces': cosmic,
            'harmony': harmony_type,
            'primary_force': primary_force
        }
    
    def generate_mystical_insight(self, analysis, team1, team2):
        team1_core = analysis['team1_analysis']['core']
        team2_core = analysis['team2_analysis']['core']
        insights = []
        if team1_core in self.sacred_numbers:
            insights.append(f"{team1} carries {self.sacred_numbers[team1_core]['power']} energy")
        if team2_core in self.sacred_numbers:
            insights.append(f"{team2} embodies {self.sacred_numbers[team2_core]['energy']} vibration")
        universal = analysis['cosmic_forces']['universal']
        if universal in self.sacred_numbers:
            insights.append(f"Universal energy: {self.sacred_numbers[universal]['element']}")
        insights.append(f"Divine proportion shows: {analysis['harmony']}")
        return insights

# ============= BULK PROCESSING FUNCTION =============
def process_bulk_matches(df, oracle, advanced_analyzer):
    """Process multiple matches from a CSV dataframe"""
    results = []
    for idx, row in df.iterrows():
        try:
            team1 = str(row['Team1']).strip()
            team2 = str(row['Team2']).strip()
            date_str = str(row['Date']).strip()  # Format: DD-MM-YYYY
            time_str = str(row['Time']).strip()  # Format: HH:MM
            # Get basic analysis
            analysis = oracle.divine_prediction_algorithm(team1, team2, round_num=1, cosmic_seed=None, use_current_date=False)
            # Get team numbers
            team1_nums = (
                analysis['team1_analysis']['core'],
                analysis['team1_analysis']['soul'],
                analysis['team1_analysis']['outer']
            )
            team2_nums = (
                analysis['team2_analysis']['core'],
                analysis['team2_analysis']['soul'],
                analysis['team2_analysis']['outer']
            )
            # Run advanced analysis
            result = advanced_analyzer.analyze_match(team1_nums, team2_nums, date_str, time_str)
            # Generate CSV row data (now includes new metrics and time alignments)
            row_data = generate_csv_row_data(
                team1, team1_nums[0], team1_nums[1], team1_nums[2], 
                result['team1']['composite']['C'], result['team1']['score'],
                result['team1']['composite']['S'], result['team1']['composite']['D'], 
                result['team1']['composite']['A'],
                team2, team2_nums[0], team2_nums[1], team2_nums[2],
                result['team2']['composite']['C'], result['team2']['score'],
                result['team2']['composite']['S'], result['team2']['composite']['D'],
                result['team2']['composite']['A'],
                result['day_vibration'], result['time_vibration'],
                result['winner'], result['confidence'],
                result['team1']['time_align'], result['team2']['time_align'], # <-- Pass time alignments
                result['team1']['day_align'], result['team2']['day_align']    # <-- Pass day alignments
            )
            # Add date and time
            row_data['Match_Date'] = date_str
            row_data['Match_Time'] = time_str
            results.append(row_data)
        except Exception as e:
            st.error(f"Error processing row {idx}: {str(e)}")
            continue
    # Convert to DataFrame
    results_df = pd.DataFrame(results)
    if not results_df.empty:
        # Apply the new prediction logics to the DataFrame
        results_df['Weighted_Vote_Prediction'] = results_df.apply(predict_outcome_weighted_vote, axis=1)
        results_df['Agreement_Prediction'] = results_df.apply(predict_outcome_agreement, axis=1)
    return results_df

# ============= STREAMLIT APP =============
def main():
    st.set_page_config(page_title="⚽ Football Predictor", layout="wide")
    # Initialize session state
    if 'analysis_done' not in st.session_state:
        st.session_state.analysis_done = False
    if 'analysis' not in st.session_state:
        st.session_state.analysis = None
    if 'team1' not in st.session_state:
        st.session_state.team1 = "Arsenal"
    if 'team2' not in st.session_state:
        st.session_state.team2 = "Liverpool"
    if 'match_date' not in st.session_state:
        st.session_state.match_date = datetime.now().date()
    if 'match_time' not in st.session_state:
        st.session_state.match_time = datetime.strptime("15:00", "%H:%M").time()
    if 'bulk_results' not in st.session_state:
        st.session_state.bulk_results = None
    st.title("⚽ Football Match Predictor")
    st.markdown("### Advanced Numerology Analysis")
    oracle = MysticFootballOracle()
    advanced_analyzer = AdvancedNumerologyAnalyzer()
    # Create tabs for single and bulk analysis
    tab1, tab2 = st.tabs(["ðŸŽ¯ Single Match Analysis", "📊 Bulk Match Analysis"])
    # ============= TAB 1: SINGLE MATCH ANALYSIS =============
    with tab1:
        with st.sidebar:
            st.header("âš™ï¸ Match Configuration")
            team1 = st.text_input("Team 1 Name:", value=st.session_state.team1)
            team2 = st.text_input("Team 2 Name:", value=st.session_state.team2)
            round_num = st.slider("Round Number:", min_value=1, max_value=38, value=1)
            cosmic_seed = st.text_input("Cosmic Seed (optional):")
            st.markdown("---")
            use_current_date = st.checkbox("Use Current Date for Cosmic Timing", value=False)
            predict_button = st.button("🔮 Generate Predictions", type="primary", use_container_width=True)
            st.info("ðŸ’¡ Stable predictions: same inputs = same outputs")
        if predict_button and team1 and team2:
            st.session_state.analysis_done = True
            st.session_state.team1 = team1
            st.session_state.team2 = team2
            st.session_state.round_num = round_num
            st.session_state.cosmic_seed = cosmic_seed
            st.session_state.use_current_date = use_current_date
            st.session_state.analysis = oracle.divine_prediction_algorithm(
                team1, team2, round_num, 
                cosmic_seed if cosmic_seed else None,
                use_current_date=use_current_date
            )
        if st.session_state.analysis_done and st.session_state.analysis:
            analysis = st.session_state.analysis
            team1 = st.session_state.team1
            team2 = st.session_state.team2
            round_num = st.session_state.round_num
            cosmic_seed = st.session_state.cosmic_seed
            use_current_date = st.session_state.use_current_date
            col1, col2 = st.columns(2)
            with col1:
                st.markdown("## 🔮 Mystical Oracle")
                st.markdown("*Ancient Numerology*")
                prediction = oracle.vibrational_predictions[analysis['prediction_id']]
                st.info(f"**Match:** {team1.upper()} vs {team2.upper()}")
                with st.expander("📜 Numerological Analysis", expanded=True):
                    col1a, col1b = st.columns(2)
                    with col1a:
                        st.markdown(f"**{team1.upper()}:**")
                        st.write(f"Core: {analysis['team1_analysis']['core']}")
                        st.write(f"Soul: {analysis['team1_analysis']['soul']}")
                        st.write(f"Outer: {analysis['team1_analysis']['outer']}")
                    with col1b:
                        st.markdown(f"**{team2.upper()}:**")
                        st.write(f"Core: {analysis['team2_analysis']['core']}")
                        st.write(f"Soul: {analysis['team2_analysis']['soul']}")
                        st.write(f"Outer: {analysis['team2_analysis']['outer']}")
                with st.expander("🌌 Cosmic Influences"):
                    cosmic = analysis['cosmic_forces']
                    col1c, col1d = st.columns(2)
                    with col1c:
                        st.metric("Day Energy", cosmic['day'])
                        st.metric("Month Power", cosmic['month'])
                    with col1d:
                        st.metric("Year Vibration", cosmic['year'])
                        st.metric("Universal Day", cosmic['universal'])
                    st.write(f"**Divine Harmony:** {analysis['harmony']}")
                st.success(f"**⚡ PREDICTION:**\n{prediction}")
                harmony_bonus = 20 if "GOLDEN" in analysis['harmony'] else 10
                base_confidence = abs(hash(f"{team1}{team2}{round_num}{cosmic_seed}")) % 15 + 70
                confidence = min(95, base_confidence + harmony_bonus)
                st.metric("Confidence", f"{confidence}%")
            st.markdown("---")
            st.markdown("## 🔬 Advanced Numerology Analysis")
            st.markdown("*ChatGPT-Style Deep Analysis*")
            adv_col1, adv_col2, adv_col3 = st.columns(3)
            with adv_col1:
                new_date = st.date_input("Match Date:", value=st.session_state.match_date, key="date_input")
                if new_date != st.session_state.match_date:
                    st.session_state.match_date = new_date
                date_str = st.session_state.match_date.strftime("%d-%m-%Y")
            with adv_col2:
                new_time = st.time_input("Match Time:", value=st.session_state.match_time, key="time_input")
                if new_time != st.session_state.match_time:
                    st.session_state.match_time = new_time
                time_str = st.session_state.match_time.strftime("%H:%M")
            with adv_col3:
                st.write("")
                st.write("")
                run_advanced = st.button("🔬 Run Advanced Analysis", use_container_width=True)
            if run_advanced:
                team1_nums = (
                    analysis['team1_analysis']['core'],
                    analysis['team1_analysis']['soul'],
                    analysis['team1_analysis']['outer']
                )
                team2_nums = (
                    analysis['team2_analysis']['core'],
                    analysis['team2_analysis']['soul'],
                    analysis['team2_analysis']['outer']
                )
                result = advanced_analyzer.analyze_match(team1_nums, team2_nums, date_str, time_str)
                # Generate CSV row data (includes new metrics and time alignments)
                row_data = generate_csv_row_data(
                    team1, team1_nums[0], team1_nums[1], team1_nums[2],
                    result['team1']['composite']['C'], result['team1']['score'],
                    result['team1']['composite']['S'], result['team1']['composite']['D'],
                    result['team1']['composite']['A'],
                    team2, team2_nums[0], team2_nums[1], team2_nums[2],
                    result['team2']['composite']['C'], result['team2']['score'],
                    result['team2']['composite']['S'], result['team2']['composite']['D'],
                    result['team2']['composite']['A'],
                    result['day_vibration'], result['time_vibration'],
                    result['winner'], result['confidence'],
                    result['team1']['time_align'], result['team2']['time_align'], # <-- Pass time alignments
                    result['team1']['day_align'], result['team2']['day_align']    # <-- Pass day alignments
                )
                # Generate Energy Table - NOW INCLUDES TIME ALIGNMENTS AND THE NEW SUM ROW
                energy_table_md = generate_energy_markdown_table(
                    team1, team1_nums[0], team1_nums[1], team1_nums[2], 
                    result['team1']['composite']['C'], result['team1']['score'],
                    result['team1']['composite']['S'], result['team1']['composite']['D'], 
                    result['team1']['composite']['A'],
                    team2, team2_nums[0], team2_nums[1], team2_nums[2],
                    result['team2']['composite']['C'], result['team2']['score'],
                    result['team2']['composite']['S'], result['team2']['composite']['D'],
                    result['team2']['composite']['A'],
                    result['day_vibration'], result['time_vibration'],
                    result['team1']['time_align'], result['team2']['time_align'] # <-- Pass time alignments
                )
                st.markdown("---")
                st.markdown("### 🧭 Energy Compatibility Table")
                st.markdown(energy_table_md)
                
                # Generate and display Summary Table
                summary_table_md = generate_summary_table(
                    team1, team1_nums[0], team1_nums[1], team1_nums[2],
                    result['team1']['score'], result['team1']['composite']['S'],
                    team2, team2_nums[0], team2_nums[1], team2_nums[2],
                    result['team2']['score'], result['team2']['composite']['S'],
                    result['day_vibration'], result['time_vibration']
                )
                st.markdown("### 📋 Summary Table")
                st.markdown(summary_table_md)
                
                st.markdown("---")
                st.markdown("### 📊 Calculated Traits")
                team_col1, team_col2 = st.columns(2)
                with team_col1:
                    st.markdown(f"## 🔴 {team1.upper()}")
                    st.write(f"âš”ï¸ Offense: {result['team1']['composite']['A']:.3f}")
                    st.write(f"ðŸ›¡ï¸ Defense: {result['team1']['composite']['D']:.3f}")
                    st.write(f"ðŸŽ¨ Creativity: {result['team1']['composite']['C']:.3f}")
                    st.write(f"⚡ Speed: {result['team1']['composite']['S']:.3f}")
                    st.write(f"🤝 Teamwork: {result['team1']['composite']['T']:.3f}")
                    st.write(f"ðŸ’ª Physical: {result['team1']['composite']['P']:.3f}")
                    st.write(f"ðŸ“… Day Alignment: {result['team1']['day_align']:.3f}")
                    st.write(f"â° Time Alignment: {result['team1']['time_align']:.3f}")
                    st.metric("**Final Score**", f"{result['team1']['score']:.4f}")
                with team_col2:
                    st.markdown(f"## 🟢 {team2.upper()}")
                    st.write(f"âš”ï¸ Offense: {result['team2']['composite']['A']:.3f}")
                    st.write(f"ðŸ›¡ï¸ Defense: {result['team2']['composite']['D']:.3f}")
                    st.write(f"ðŸŽ¨ Creativity: {result['team2']['composite']['C']:.3f}")
                    st.write(f"⚡ Speed: {result['team2']['composite']['S']:.3f}")
                    st.write(f"🤝 Teamwork: {result['team2']['composite']['T']:.3f}")
                    st.write(f"ðŸ’ª Physical: {result['team2']['composite']['P']:.3f}")
                    st.write(f"ðŸ“… Day Alignment: {result['team2']['day_align']:.3f}")
                    st.write(f"â° Time Alignment: {result['team2']['time_align']:.3f}")
                    st.metric("**Final Score**", f"{result['team2']['score']:.4f}")
                st.markdown("---")
                st.markdown("### âš–ï¸ Comparative Energy Analysis")
                team1_cosmic_score = result['team1']['cosmic_alignment']['score']
                team2_cosmic_score = result['team2']['cosmic_alignment']['score']
                comp_col1, comp_col2 = st.columns(2)
                with comp_col1:
                    st.markdown(f"**🔴 {team1.upper()}:**")
                    st.write(f"Cosmic Alignment Score: {team1_cosmic_score}")
                    if result['team1']['cosmic_alignment']['matches']:
                        st.success("âœ… Alignments:")
                        for match in result['team1']['cosmic_alignment']['matches']:
                            st.write(f"• {match}")
                    if result['team1']['cosmic_alignment']['conflicts']:
                        st.warning("âš ï¸ Conflicts:")
                        for conflict in result['team1']['cosmic_alignment']['conflicts']:
                            st.write(f"• {conflict}")
                with comp_col2:
                    st.markdown(f"**🟢 {team2.upper()}:**")
                    st.write(f"Cosmic Alignment Score: {team2_cosmic_score}")
                    if result['team2']['cosmic_alignment']['matches']:
                        st.success("âœ… Alignments:")
                        for match in result['team2']['cosmic_alignment']['matches']:
                            st.write(f"• {match}")
                    if result['team2']['cosmic_alignment']['conflicts']:
                        st.warning("âš ï¸ Conflicts:")
                        for conflict in result['team2']['cosmic_alignment']['conflicts']:
                            st.write(f"• {conflict}")
                st.markdown("---")
                st.markdown("### 🔑 Key Insight")
                if team1_cosmic_score > team2_cosmic_score:
                    st.success(f"""
                    ðŸ‡¦ðŸ‡ª **{team1}** Ø£ÙƒØ«Ø± Ø§Ù†Ø³Ø¬Ø§Ù…Ø§Ù‹ Ù…Ø¹ Ø·Ø§Ù‚Ø© Ø§Ù„ÙŠÙˆÙ…/Ø§Ù„Ø³Ø§Ø¹Ø©. Ø§Ù„Ø·Ø§Ù‚Ø© Ø§Ù„Ø¯Ø§Ø®Ù„ÙŠØ© ØªÙØªØ±Ø¬Ù… Ø¨Ø´ÙƒÙ„ Ø£ÙØ¶Ù„ Ù„Ù„Ù…Ù„Ø¹Ø¨.
                    ðŸ‡¬ðŸ‡§ **{team1}** better aligned with day/time energy. Internal energy translates better to the field.
                    """)
                elif team2_cosmic_score > team1_cosmic_score:
                    st.success(f"""
                    ðŸ‡¦ðŸ‡ª **{team2}** Ø£ÙƒØ«Ø± Ø§Ù†Ø³Ø¬Ø§Ù…Ø§Ù‹ Ù…Ø¹ Ø·Ø§Ù‚Ø© Ø§Ù„ÙŠÙˆÙ…/Ø§Ù„Ø³Ø§Ø¹Ø©. Ø§Ù„Ø·Ø§Ù‚Ø© Ø§Ù„Ø¯Ø§Ø®Ù„ÙŠØ© ØªÙØªØ±Ø¬Ù… Ø¨Ø´ÙƒÙ„ Ø£ÙØ¶Ù„ Ù„Ù„Ù…Ù„Ø¹Ø¨.
                    ðŸ‡¬ðŸ‡§ **{team2}** better aligned with day/time energy. Internal energy translates better to the field.
                    """)
                else:
                    st.info("""
                    ðŸ‡¦ðŸ‡ª Ø§Ù„ÙØ±ÙŠÙ‚Ø§Ù† Ù…ØªÙ‚Ø§Ø±Ø¨Ø§Ù† ÙÙŠ Ø§Ù„Ø§Ù†Ø³Ø¬Ø§Ù… Ø§Ù„ÙƒÙˆÙ†ÙŠ.
                    ðŸ‡¬ðŸ‡§ Both teams similarly aligned cosmically.
                    """)
                st.markdown("---")
                st.markdown("### ðŸ“ˆ Winner Prediction")
                winner_col1, winner_col2, winner_col3 = st.columns(3)
                with winner_col1:
                    if result['winner'] == 'Team 1':
                        st.success(f"ðŸ† **{team1} WINS**")
                    else:
                        st.info(f"{team1}")
                with winner_col2:
                    if result['winner'] == 'Draw':
                        st.warning("🤝 **DRAW**")
                    else:
                        st.info("VS")
                with winner_col3:
                    if result['winner'] == 'Team 2':
                        st.success(f"ðŸ† **{team2} WINS**")
                    else:
                        st.info(f"{team2}")
                st.metric("Prediction Confidence", f"{result['confidence']}%")
                # --- NEW: Display calculated metrics for single match ---
                st.markdown("---")
                st.markdown("### 🧮 Calculated Metrics Summary")
                metrics_df = pd.DataFrame([row_data]) # Create a single-row DataFrame
                # Include Time Alignments and new TA_CR metrics in the summary display
                st.dataframe(metrics_df[['Team1_Name', 'Team2_Name', 'Team1_Time_Align', 'Team2_Time_Align', 'TA_CR_Team1', 'TA_CR_Team2', 'TA_CR_FS_Team1', 'TA_CR_FS_Team2', 'CO_R_DT_R_TEAM1', 'CO_R_DT_R_TEAM2', 'CO_R_DT_R_TEAM1FS', 'CO_R_DT_R_TEAM2FS', 'Team1Sum', 'Team2Sum', 'Team1SumfoisFS', 'Team2SumfoisFS', 'FSCRT1', 'FSCRT2', 'CO_R_DT_R_TEAM1_FSCRT1', 'CO_R_DT_R_TEAM2_FSCRT2', 'NMT1', 'NMT2', 'Team1_Unreduced_Sum', 'Team1_Unreduced_Sum_Reduced', 'Team2_Unreduced_Sum', 'Team2_Unreduced_Sum_Reduced']], use_container_width=True) # <-- Added NMT1, NMT2 and the new unreduced sums
                # --- NEW: Display new prediction logic results for single match ---
                st.markdown("---")
                st.markdown("### 🧠 New Prediction Logic Results (Single Match)")
                single_match_df = metrics_df.copy()
                single_match_df['Weighted_Vote_Prediction'] = single_match_df.apply(predict_outcome_weighted_vote, axis=1)
                single_match_df['Agreement_Prediction'] = single_match_df.apply(predict_outcome_agreement, axis=1)
                pred_col1, pred_col2 = st.columns(2)
                with pred_col1:
                     st.metric("Weighted Vote Prediction", single_match_df['Weighted_Vote_Prediction'].iloc[0])
                with pred_col2:
                     st.metric("Agreement-Based Prediction", single_match_df['Agreement_Prediction'].iloc[0])
        elif not team1 or not team2:
            st.warning("âš ï¸ Please enter both team names")
        else:
            st.markdown("""
            ## Welcome to Football Predictor
            This app uses **ChatGPT-style numerology analysis** to predict match outcomes.
            ### Features:
            - 🔮 Mystical Oracle (traditional numerology)
            - 🔬 Advanced Analysis (deep cosmic alignment)
            Enter team names and click "Generate Predictions" to start!
            """)
    # ============= TAB 2: BULK MATCH ANALYSIS =============
    with tab2:
        st.markdown("## 📊 Bulk Match Analysis")
        st.markdown("Upload a CSV file with multiple matches to analyze them all at once.")
        st.markdown("""
        ### 📋 CSV Format Requirements:
        Your CSV file should have the following columns:
        - **Team1**: Name of the first team
        - **Team2**: Name of the second team
        - **Date**: Match date in format DD-MM-YYYY (e.g., 25-10-2025)
        - **Time**: Match time in format HH:MM (e.g., 20:00)
        **Example:**
        Team1,Team2,Date,Time
        Arsenal,Liverpool,25-10-2025,20:00
        Manchester United,Chelsea,26-10-2025,15:30
        """)
        # Download sample CSV
        sample_data = {
            'Team1': ['Arsenal', 'Manchester United', 'Barcelona'],
            'Team2': ['Liverpool', 'Chelsea', 'Real Madrid'],
            'Date': ['25-10-2025', '26-10-2025', '27-10-2025'],
            'Time': ['20:00', '15:30', '18:45']
        }
        sample_df = pd.DataFrame(sample_data)
        sample_csv = sample_df.to_csv(index=False)
        st.download_button(
            label="📥 Download Sample CSV Template",
            data=sample_csv,
            file_name="sample_matches.csv",
            mime="text/csv",
            use_container_width=True
        )
        st.markdown("---")
        # File uploader
        uploaded_file = st.file_uploader("Upload your matches CSV file", type=['csv'])
        if uploaded_file is not None:
            try:
                # Read the CSV file
                df = pd.read_csv(uploaded_file)
                # Validate columns
                required_columns = ['Team1', 'Team2', 'Date', 'Time']
                if not all(col in df.columns for col in required_columns):
                    st.error(f"âŒ CSV must contain columns: {', '.join(required_columns)}")
                else:
                    st.success(f"âœ… File uploaded successfully! Found {len(df)} matches.")
                    # Show preview
                    with st.expander("📋 Preview uploaded data", expanded=True):
                        st.dataframe(df, use_container_width=True)
                    # Process button
                    if st.button("ðŸš€ Process All Matches", type="primary", use_container_width=True):
                        with st.spinner("Processing matches... This may take a moment."):
                            results_df = process_bulk_matches(df, oracle, advanced_analyzer)
                            st.session_state.bulk_results = results_df
                        st.success(f"âœ… Successfully processed {len(results_df)} matches!")
            except Exception as e:
                st.error(f"âŒ Error reading file: {str(e)}")
        # Display results if available
        if st.session_state.bulk_results is not None:
            st.markdown("---")
            st.markdown("### 📊 Analysis Results")
            results_df = st.session_state.bulk_results
            # Show summary statistics
            st.markdown("#### ðŸ“ˆ Summary Statistics")
            summary_col1, summary_col2, summary_col3 = st.columns(3)
            with summary_col1:
                team1_wins = len(results_df[results_df['Winner'] == 'Team 1'])
                st.metric("Team 1 Wins", team1_wins)
            with summary_col2:
                draws = len(results_df[results_df['Winner'] == 'Draw'])
                st.metric("Draws", draws)
            with summary_col3:
                team2_wins = len(results_df[results_df['Winner'] == 'Team 2'])
                st.metric("Team 2 Wins", team2_wins)
            # --- NEW: Display calculated metrics table for bulk analysis ---
            st.markdown("---")
            st.markdown("### 🧮 Calculated Metrics Summary Table")
            # Include Time Alignments and new TA_CR metrics in the summary display
            st.dataframe(results_df[['Team1_Name', 'Team2_Name', 'Team1_Time_Align', 'Team2_Time_Align', 'TA_CR_Team1', 'TA_CR_Team2', 'TA_CR_FS_Team1', 'TA_CR_FS_Team2', 'CO_R_DT_R_TEAM1', 'CO_R_DT_R_TEAM2', 'CO_R_DT_R_TEAM1FS', 'CO_R_DT_R_TEAM2FS', 'Team1Sum', 'Team2Sum', 'Team1SumfoisFS', 'Team2SumfoisFS', 'FSCRT1', 'FSCRT2', 'CO_R_DT_R_TEAM1_FSCRT1', 'CO_R_DT_R_TEAM2_FSCRT2', 'NMT1', 'NMT2', 'Team1_Unreduced_Sum', 'Team1_Unreduced_Sum_Reduced', 'Team2_Unreduced_Sum', 'Team2_Unreduced_Sum_Reduced']], use_container_width=True, height=600) # <-- Added NMT1, NMT2 and the new unreduced sums
            # --- NEW: Display new prediction logic results for bulk analysis ---
            st.markdown("---")
            st.markdown("### 🧠 New Prediction Logic Results (Bulk Analysis)")
            # Calculate metrics based on the new predictions
            total_matches = len(results_df)
            weighted_vote_predictions = results_df['Weighted_Vote_Prediction'].value_counts()
            agreement_predictions = results_df['Agreement_Prediction'].value_counts()
            # Summary statistics for new predictions
            pred_summary_col1, pred_summary_col2 = st.columns(2)
            with pred_summary_col1:
                st.metric("Total Matches Processed", total_matches)
                st.metric("Weighted Vote Predictions", len(results_df[results_df['Weighted_Vote_Prediction'] != 'NO_PRED']))
            with pred_summary_col2:
                st.metric("Agreement Predictions Made", len(results_df[results_df['Agreement_Prediction'] != 'NO_PRED']))
                # Example: Calculate agreement rate (optional)
                agreement_rate = len(results_df[results_df['Agreement_Prediction'] != 'NO_PRED']) / total_matches if total_matches > 0 else 0
                st.metric("Agreement Rate", f"{agreement_rate:.2%}")
            # Show prediction breakdowns
            pred_breakdown_col1, pred_breakdown_col2 = st.columns(2)
            with pred_breakdown_col1:
                 st.subheader("Weighted Vote Predictions")
                 st.bar_chart(weighted_vote_predictions)
                 st.dataframe(weighted_vote_predictions.to_frame(name='Count'))
            with pred_breakdown_col2:
                 st.subheader("Agreement-Based Predictions")
                 # Filter out 'NO_PRED' for the chart
                 agreement_predictions_chart = agreement_predictions.drop('NO_PRED', errors='ignore')
                 if not agreement_predictions_chart.empty:
                     st.bar_chart(agreement_predictions_chart)
                 st.dataframe(agreement_predictions.to_frame(name='Count'))
            # Show full results table
            st.markdown("#### 📋 Detailed Results")
            # Create a simplified view for display
            display_columns = [
                'Match_Date', 'Match_Time', 'Team1_Name', 'Team2_Name',
                'Team1_Final_Score', 'Team2_Final_Score', 'Winner', 'Confidence',
                'Weighted_Vote_Prediction', 'Agreement_Prediction', # <-- Added new predictions to display
                'Team1_Time_Align', 'Team2_Time_Align', # <-- Added Time Alignments to display
                'NMT1', 'NMT2', # <-- Added NMT1, NMT2 to display
                'Team1_Unreduced_Sum', 'Team2_Unreduced_Sum' # <-- Added the new unreduced sums to display
            ]
            if all(col in results_df.columns for col in display_columns):
                display_df = results_df[display_columns].copy()
                display_df = display_df.rename(columns={
                    'Match_Date': 'Date',
                    'Match_Time': 'Time',
                    'Team1_Name': 'Team 1',
                    'Team2_Name': 'Team 2',
                    'Team1_Final_Score': 'Team 1 Score',
                    'Team2_Final_Score': 'Team 2 Score',
                    'Confidence': 'Confidence %',
                    'Weighted_Vote_Prediction': 'WV Pred', # <-- Rename for display
                    'Agreement_Prediction': 'Agr Pred', # <-- Rename for display
                    'Team1_Time_Align': 'T1 Time Align', # <-- Rename for display
                    'Team2_Time_Align': 'T2 Time Align',  # <-- Rename for display
                    'NMT1': 'NMT1', # <-- Rename for display (or keep as is)
                    'NMT2': 'NMT2',  # <-- Rename for display (or keep as is)
                    'Team1_Unreduced_Sum': 'T1 Sum Unred', # <-- Rename for display
                    'Team2_Unreduced_Sum': 'T2 Sum Unred',  # <-- Rename for display
                })
                st.dataframe(display_df, use_container_width=True, height=400)
            # Show expandable detailed view
            with st.expander("ðŸ” View Complete Data (All Columns)"):
                st.dataframe(results_df, use_container_width=True, height=600)
            # Individual match details
            st.markdown("---")
            st.markdown("### ðŸ”Ž View Individual Match Details")
            match_options = [
                f"{row['Team1_Name']} vs {row['Team2_Name']} ({row['Match_Date']})" 
                for idx, row in results_df.iterrows()
            ]
            selected_match = st.selectbox("Select a match to view details:", match_options)
            if selected_match:
                match_idx = match_options.index(selected_match)
                match_data = results_df.iloc[match_idx]
                st.markdown(f"#### 📊 {match_data['Team1_Name']} vs {match_data['Team2_Name']}")
                st.markdown(f"**Date:** {match_data['Match_Date']} | **Time:** {match_data['Match_Time']}")
                # Create energy table for selected match - NOW INCLUDES TIME ALIGNMENTS AND THE NEW SUM ROW
                energy_table_md = generate_energy_markdown_table(
                    match_data['Team1_Name'], 
                    match_data['Team1_Core'], 
                    match_data['Team1_Soul'], 
                    match_data['Team1_Outer'],
                    match_data['Team1_Creativity'], 
                    match_data['Team1_Final_Score'],
                    match_data['Team1_Speed'], 
                    match_data['Team1_Defense'], 
                    match_data['Team1_Offense'],
                    match_data['Team2_Name'], 
                    match_data['Team2_Core'], 
                    match_data['Team2_Soul'], 
                    match_data['Team2_Outer'],
                    match_data['Team2_Creativity'], 
                    match_data['Team2_Final_Score'],
                    match_data['Team2_Speed'], 
                    match_data['Team2_Defense'], 
                    match_data['Team2_Offense'],
                    match_data['Day_Vibration'], 
                    match_data['Time_Vibration'],
                    match_data['Team1_Time_Align'], match_data['Team2_Time_Align'] # <-- Pass time alignments
                )
                st.markdown(energy_table_md)
                
                # Generate and display Summary Table for bulk analysis
                summary_table_md = generate_summary_table(
                    match_data['Team1_Name'], 
                    match_data['Team1_Core'], 
                    match_data['Team1_Soul'], 
                    match_data['Team1_Outer'],
                    match_data['Team1_Final_Score'],
                    match_data['Team1_Speed'],
                    match_data['Team2_Name'], 
                    match_data['Team2_Core'], 
                    match_data['Team2_Soul'], 
                    match_data['Team2_Outer'],
                    match_data['Team2_Final_Score'],
                    match_data['Team2_Speed'],
                    match_data['Day_Vibration'], 
                    match_data['Time_Vibration']
                )
                st.markdown("### 📋 Summary Table")
                st.markdown(summary_table_md)
                
                # Show winner prediction
                st.markdown("---")
                winner_display_col1, winner_display_col2, winner_display_col3 = st.columns(3)
                with winner_display_col1:
                    if match_data['Winner'] == 'Team 1':
                        st.success(f"ðŸ† **{match_data['Team1_Name']} WINS**")
                    else:
                        st.info(f"{match_data['Team1_Name']}")
                        st.write(f"Score: {match_data['Team1_Final_Score']:.3f}")
                with winner_display_col2:
                    if match_data['Winner'] == 'Draw':
                        st.warning("🤝 **DRAW**")
                    else:
                        st.info("**VS**")
                with winner_display_col3:
                    if match_data['Winner'] == 'Team 2':
                        st.success(f"ðŸ† **{match_data['Team2_Name']} WINS**")
                    else:
                        st.info(f"{match_data['Team2_Name']}")
                        st.write(f"Score: {match_data['Team2_Final_Score']:.3f}")
                st.metric("Prediction Confidence", f"{match_data['Confidence']}%")
                # Detailed stats comparison
                st.markdown("---")
                st.markdown("#### 📊 Detailed Statistics Comparison")
                stats_col1, stats_col2 = st.columns(2)
                with stats_col1:
                    st.markdown(f"##### 🔴 {match_data['Team1_Name']}")
                    st.write(f"**Core Number:** {match_data['Team1_Core']}")
                    st.write(f"**Soul Number:** {match_data['Team1_Soul']}")
                    st.write(f"**Outer Number:** {match_data['Team1_Outer']}")
                    st.write(f"**Core+Soul+Outer:** {match_data['Team1_CSO_Total']} → {match_data['Team1_CSO_Reduced']}")
                    st.write(f"**Core+Soul:** {match_data['Team1_CS_Total']} → {match_data['Team1_CS_Reduced']}")
                    st.write(f"**Core+Outer:** {match_data['Team1_CO_Total']} → {match_data['Team1_CO_Reduced']}")
                    st.write(f"**Soul+Outer:** {match_data['Team1_SO_Total']} → {match_data['Team1_SO_Reduced']}")
                    st.write(f"**Observations:** {match_data['Team1_Observations_Total']} → {match_data['Team1_Observations_Reduced']}")
                    st.markdown("**Attributes:**")
                    st.write(f"âš”ï¸ Offense: {match_data['Team1_Offense']:.3f}")
                    st.write(f"ðŸ›¡ï¸ Defense: {match_data['Team1_Defense']:.3f}")
                    st.write(f"⚡ Speed: {match_data['Team1_Speed']:.3f}")
                    st.write(f"ðŸŽ¨ Creativity: {match_data['Team1_Creativity']:.3f}")
                    st.write(f"â° Time Alignment: {match_data['Team1_Time_Align']:.3f}")
                with stats_col2:
                    st.markdown(f"##### 🟢 {match_data['Team2_Name']}")
                    st.write(f"**Core Number:** {match_data['Team2_Core']}")
                    st.write(f"**Soul Number:** {match_data['Team2_Soul']}")
                    st.write(f"**Outer Number:** {match_data['Team2_Outer']}")
                    st.write(f"**Core+Soul+Outer:** {match_data['Team2_CSO_Total']} → {match_data['Team2_CSO_Reduced']}")
                    st.write(f"**Core+Soul:** {match_data['Team2_CS_Total']} → {match_data['Team2_CS_Reduced']}")
                    st.write(f"**Core+Outer:** {match_data['Team2_CO_Total']} → {match_data['Team2_CO_Reduced']}")
                    st.write(f"**Soul+Outer:** {match_data['Team2_SO_Total']} → {match_data['Team2_SO_Reduced']}")
                    st.write(f"**Observations:** {match_data['Team2_Observations_Total']} → {match_data['Team2_Observations_Reduced']}")
                    st.markdown("**Attributes:**")
                    st.write(f"âš”ï¸ Offense: {match_data['Team2_Offense']:.3f}")
                    st.write(f"ðŸ›¡ï¸ Defense: {match_data['Team2_Defense']:.3f}")
                    st.write(f"⚡ Speed: {match_data['Team2_Speed']:.3f}")
                    st.write(f"ðŸŽ¨ Creativity: {match_data['Team2_Creativity']:.3f}")
                    st.write(f"â° Time Alignment: {match_data['Team2_Time_Align']:.3f}")
                # Cosmic timing info
                st.markdown("---")
                st.markdown("#### 🌌 Cosmic Timing")
                cosmic_col1, cosmic_col2, cosmic_col3 = st.columns(3)
                with cosmic_col1:
                    st.metric("Day Vibration", match_data['Day_Vibration'])
                with cosmic_col2:
                    st.metric("Time Vibration", match_data['Time_Vibration'])
                with cosmic_col3:
                    dt_total = match_data['DayTime_Total']
                    dt_reduced = match_data['DayTime_Reduced']
                    st.metric("Day+Time", f"{dt_total} → {dt_reduced}")
                # --- NEW: Display calculated metrics for selected individual match ---
                st.markdown("---")
                st.markdown("### 🧮 Calculated Metrics for Selected Match")
                individual_metrics_df = pd.DataFrame([match_data]) # Create a single-row DataFrame
                # Include Time Alignments and new TA_CR metrics in the summary display
                st.dataframe(individual_metrics_df[['Team1_Name', 'Team2_Name', 'Team1_Time_Align', 'Team2_Time_Align', 'TA_CR_Team1', 'TA_CR_Team2', 'TA_CR_FS_Team1', 'TA_CR_FS_Team2', 'CO_R_DT_R_TEAM1', 'CO_R_DT_R_TEAM2', 'CO_R_DT_R_TEAM1FS', 'CO_R_DT_R_TEAM2FS', 'Team1Sum', 'Team2Sum', 'Team1SumfoisFS', 'Team2SumfoisFS', 'FSCRT1', 'FSCRT2', 'CO_R_DT_R_TEAM1_FSCRT1', 'CO_R_DT_R_TEAM2_FSCRT2', 'NMT1', 'NMT2', 'Team1_Unreduced_Sum', 'Team1_Unreduced_Sum_Reduced', 'Team2_Unreduced_Sum', 'Team2_Unreduced_Sum_Reduced']], use_container_width=True) # <-- Added NMT1, NMT2 and the new unreduced sums
                # --- NEW: Display new prediction logic results for selected individual match ---
                st.markdown("---")
                st.markdown("### 🧠 New Prediction Logic for Selected Match")
                selected_match_df = individual_metrics_df.copy()
                selected_match_df['Weighted_Vote_Prediction'] = selected_match_df.apply(predict_outcome_weighted_vote, axis=1)
                selected_match_df['Agreement_Prediction'] = selected_match_df.apply(predict_outcome_agreement, axis=1)
                pred_ind_col1, pred_ind_col2 = st.columns(2)
                with pred_ind_col1:
                     st.metric("Weighted Vote Prediction", selected_match_df['Weighted_Vote_Prediction'].iloc[0])
                with pred_ind_col2:
                     st.metric("Agreement-Based Prediction", selected_match_df['Agreement_Prediction'].iloc[0])
        else:
            st.info("ðŸ‘† Upload a CSV file to start bulk analysis")

if __name__ == "__main__":
    main()