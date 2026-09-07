#!/usr/bin/env python
"""
04_generate_analytics.py - Historical Analytics Engine & Priority Modeling
Generates publication-quality weightage analysis, topic priority matrix (Tier S/A/B/C),
and year-wise examination trends from authoritative canonical data.
"""

import os
import sys
import csv
import json
import collections

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TAXONOMY_PATH = os.path.join(PROJECT_ROOT, "11_BOOK_GENERATION", "02_TAXONOMY_AND_ARCHITECTURE", "01_PHASE20_MASTER_BOOK_TAXONOMY.csv")
MASTER_V5_PATH = os.path.join(PROJECT_ROOT, "02_MASTER_DATASET", "MASTER_QUESTION_DATASET_V5_CANDIDATE.csv")

OUT_WEIGHTAGE_CSV = os.path.join(PROJECT_ROOT, "HISTORICAL_WEIGHTAGE_ANALYSIS.csv")
OUT_TOPIC_MATRIX_CSV = os.path.join(PROJECT_ROOT, "TOPIC_PRIORITY_MATRIX.csv")
OUT_YEARWISE_TRENDS_CSV = os.path.join(PROJECT_ROOT, "YEARWISE_QUESTION_TRENDS.csv")

def generate_analytics():
    print("=" * 70)
    print("STEP 4: HISTORICAL ANALYTICS ENGINE & PRIORITY MODELING")
    print("=" * 70)

    with open(TAXONOMY_PATH, "r", encoding="utf-8") as f:
        tax_rows = list(csv.DictReader(f))

    # All 18 examination papers
    papers = sorted(list(set((r["examination_year"], r.get("examination_session", "").strip()) for r in tax_rows)))
    total_papers = len(papers)
    years = sorted(list(set(r["examination_year"] for r in tax_rows)))
    total_years = len(years)
    print(f"Dataset Scope: {len(tax_rows)} questions across {total_papers} papers ({total_years} years: {years[0]}-{years[-1]})")

    # -------------------------------------------------------------
    # 1. Subject-Wise Historical Weightage Analysis
    # -------------------------------------------------------------
    subj_data = collections.defaultdict(lambda: {
        "questions": 0,
        "marks": 0,
        "paper_marks": collections.defaultdict(int),
        "year_marks": collections.defaultdict(int),
        "recent_marks": 0, # 2022-2026
        "past_marks": 0   # 2012-2021
    })

    for r in tax_rows:
        subj = r["subject_name"]
        m = int(r.get("marks", 1) or 1)
        y = r["examination_year"]
        s = r.get("examination_session", "").strip()
        paper_key = (y, s)

        subj_data[subj]["questions"] += 1
        subj_data[subj]["marks"] += m
        subj_data[subj]["paper_marks"][paper_key] += m
        subj_data[subj]["year_marks"][y] += m
        if int(y) >= 2022:
            subj_data[subj]["recent_marks"] += m
        else:
            subj_data[subj]["past_marks"] += m

    weightage_rows = []
    total_marks_all = sum(d["marks"] for d in subj_data.values())

    for subj, d in sorted(subj_data.items(), key=lambda x: x[1]["marks"], reverse=True):
        avg_q_paper = d["questions"] / total_papers
        avg_m_paper = d["marks"] / total_papers
        paper_m_vals = list(d["paper_marks"].values())
        max_m = max(paper_m_vals) if paper_m_vals else 0
        min_m = min(paper_m_vals) if len(paper_m_vals) == total_papers else 0

        # Recent 5-year trend (5 papers: 2022-2026) vs past 13 papers
        recent_avg = d["recent_marks"] / 5.0
        past_avg = d["past_marks"] / 13.0
        diff = recent_avg - past_avg
        if diff > 1.0:
            trend = "INCREASING"
        elif diff < -1.0:
            trend = "DECREASING"
        else:
            trend = "STABLE"

        weight_pct = (d["marks"] / total_marks_all) * 100
        importance_score = min(100.0, (d["marks"] / total_marks_all) * 100 * 5.5)

        weightage_rows.append({
            "subject_name": subj,
            "total_questions": d["questions"],
            "total_marks": d["marks"],
            "mark_share_percentage": f"{weight_pct:.2f}%",
            "average_questions_per_paper": f"{avg_q_paper:.2f}",
            "average_marks_per_paper": f"{avg_m_paper:.2f}",
            "max_marks_in_single_paper": max_m,
            "min_marks_in_single_paper": min_m,
            "recent_5yr_average_marks": f"{recent_avg:.2f}",
            "historical_trend": trend,
            "strategic_importance_score": f"{importance_score:.1f}"
        })

    with open(OUT_WEIGHTAGE_CSV, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(weightage_rows[0].keys()))
        writer.writeheader()
        writer.writerows(weightage_rows)
    print(f"Generated: {OUT_WEIGHTAGE_CSV}")

    # -------------------------------------------------------------
    # 2. Topic Priority Matrix (NPPI & Tier S/A/B/C)
    # -------------------------------------------------------------
    topic_data = collections.defaultdict(lambda: {
        "subject": "",
        "questions": 0,
        "marks": 0,
        "years": set(),
        "papers": set(),
        "recent_q": 0,
        "past_q": 0
    })

    for r in tax_rows:
        topic = r["topic_name"]
        subj = r["subject_name"]
        m = int(r.get("marks", 1) or 1)
        y = r["examination_year"]
        s = r.get("examination_session", "").strip()
        paper_key = (y, s)

        topic_data[topic]["subject"] = subj
        topic_data[topic]["questions"] += 1
        topic_data[topic]["marks"] += m
        topic_data[topic]["years"].add(y)
        topic_data[topic]["papers"].add(paper_key)
        if int(y) >= 2022:
            topic_data[topic]["recent_q"] += 1
        else:
            topic_data[topic]["past_q"] += 1

    max_topic_q = max(d["questions"] for d in topic_data.values())
    max_topic_m = max(d["marks"] for d in topic_data.values())

    topic_matrix_rows = []
    for topic, d in topic_data.items():
        q_cnt = d["questions"]
        m_cnt = d["marks"]
        y_cnt = len(d["years"])
        p_cnt = len(d["papers"])
        freq_paper = q_cnt / total_papers
        recent_freq = d["recent_q"] / 5.0
        past_freq = d["past_q"] / 13.0

        # Trend direction
        if recent_freq > past_freq * 1.3 and d["recent_q"] >= 3:
            trend_dir = "RISING"
        elif recent_freq < past_freq * 0.7:
            trend_dir = "COOLING"
        else:
            trend_dir = "CONSISTENT"

        # Normalized Preparation Priority Index (0-100)
        # Factor 1: Question Frequency (35%)
        # Factor 2: Total Marks (25%)
        # Factor 3: Paper Consistency (20%)
        # Factor 4: Recent Momentum (20%)
        f1 = (q_cnt / max_topic_q) * 35.0
        f2 = (m_cnt / max_topic_m) * 25.0
        f3 = (p_cnt / total_papers) * 20.0
        f4 = min(1.0, (recent_freq / 2.0)) * 20.0
        nppi = min(100.0, f1 + f2 + f3 + f4)

        if nppi >= 70.0:
            tier = "TIER S (Core High-Yield)"
            depth = "Thorough Concept + Full Derivation + 100% PYQ Mastery"
            pyq_target = f"All {q_cnt} Questions"
            rev_pri = "VERY HIGH (Bi-Weekly)"
        elif nppi >= 45.0:
            tier = "TIER A (High Yield)"
            depth = "Standard Formulae + Standard Circuits + Target PYQs"
            pyq_target = f"All {q_cnt} Questions"
            rev_pri = "HIGH (Monthly)"
        elif nppi >= 25.0:
            tier = "TIER B (Moderate Yield)"
            depth = "Core Definitions + Direct Formula Application"
            pyq_target = f"Selected {max(5, q_cnt // 2)} PYQs"
            rev_pri = "MEDIUM (Quarterly)"
        else:
            tier = "TIER C (Selective Review)"
            depth = "Concept Overview + Formula Card Only"
            pyq_target = f"Representative 3-5 PYQs"
            rev_pri = "LOW (Pre-Exam Sprint)"

        topic_matrix_rows.append({
            "subject_name": d["subject"],
            "topic_name": topic,
            "total_questions": q_cnt,
            "total_marks": m_cnt,
            "papers_appeared": f"{p_cnt}/{total_papers}",
            "years_appeared": f"{y_cnt}/{total_years}",
            "questions_per_paper": f"{freq_paper:.2f}",
            "recent_5yr_questions": d["recent_q"],
            "trend_direction": trend_dir,
            "nppi_score": f"{nppi:.1f}",
            "priority_tier": tier,
            "recommended_preparation_depth": depth,
            "suggested_pyq_count": pyq_target,
            "revision_priority": rev_pri
        })

    topic_matrix_rows.sort(key=lambda x: float(x["nppi_score"]), reverse=True)

    with open(OUT_TOPIC_MATRIX_CSV, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(topic_matrix_rows[0].keys()))
        writer.writeheader()
        writer.writerows(topic_matrix_rows)
    print(f"Generated: {OUT_TOPIC_MATRIX_CSV}")

    # -------------------------------------------------------------
    # 3. Year-Wise Question Trends (All 18 Papers)
    # -------------------------------------------------------------
    paper_rows = []
    for (y, s) in papers:
        p_questions = [r for r in tax_rows if r["examination_year"] == y and r.get("examination_session", "").strip() == s]
        total_q = len(p_questions)
        total_m = sum(int(r.get("marks", 1) or 1) for r in p_questions)

        ga_qs = [r for r in p_questions if r["subject_name"] == "General Aptitude"]
        math_qs = [r for r in p_questions if r["subject_name"] == "Engineering Mathematics"]
        tech_qs = [r for r in p_questions if r["subject_name"] not in ("General Aptitude", "Engineering Mathematics")]

        mcq_cnt = sum(1 for r in p_questions if r.get("question_type") == "MCQ")
        nat_cnt = sum(1 for r in p_questions if r.get("question_type") == "NAT")
        msq_cnt = sum(1 for r in p_questions if r.get("question_type") == "MSQ")
        vis_cnt = sum(1 for r in p_questions if r.get("visual_classification") != "CLASS_V1_TEXT_ONLY")

        # Dominant technical subject
        tech_subj_counter = collections.Counter(r["subject_name"] for r in tech_qs)
        top_tech = tech_subj_counter.most_common(1)[0][0] if tech_subj_counter else "None"

        session_label = s if s else "Single Session"
        paper_id = f"GATE_{y}_{s}" if s else f"GATE_{y}"

        paper_rows.append({
            "examination_year": y,
            "examination_session": session_label,
            "paper_id": paper_id,
            "total_questions": total_q,
            "total_marks": total_m,
            "general_aptitude_questions": len(ga_qs),
            "general_aptitude_marks": sum(int(r.get("marks", 1) or 1) for r in ga_qs),
            "engineering_mathematics_questions": len(math_qs),
            "engineering_mathematics_marks": sum(int(r.get("marks", 1) or 1) for r in math_qs),
            "core_ec_technical_questions": len(tech_qs),
            "core_ec_technical_marks": sum(int(r.get("marks", 1) or 1) for r in tech_qs),
            "mcq_count": mcq_cnt,
            "nat_count": nat_cnt,
            "msq_count": msq_cnt,
            "visual_dependent_questions": vis_cnt,
            "dominant_technical_subject": top_tech
        })

    with open(OUT_YEARWISE_TRENDS_CSV, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(paper_rows[0].keys()))
        writer.writeheader()
        writer.writerows(paper_rows)
    print(f"Generated: {OUT_YEARWISE_TRENDS_CSV}")

    print("=" * 70)
    print("HISTORICAL ANALYTICS ENGINE COMPLETED")
    print("=" * 70)

if __name__ == "__main__":
    generate_analytics()
