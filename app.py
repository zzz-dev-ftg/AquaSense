import io
import json
import re
import unicodedata
from datetime import datetime
from html import escape

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MplPolygon
from matplotlib.colors import BoundaryNorm, ListedColormap, Normalize
from mpl_toolkits.axes_grid1 import make_axes_locatable
import numpy as np
import pandas as pd
import pyproj
import streamlit as st
from reference_database import (
    REFERENCE_ENTRIES,
    REFERENCE_SOURCES,
    filter_reference_entries,
    recommend_reference_topics,
)
from i18n import (
    resolve_language,
    translate,
    translate_dataframe,
    translate_markup,
)
from scipy.spatial import ConvexHull, Delaunay, QhullError, cKDTree

def t(value):
    language = resolve_language(st.session_state.get("aquasense_language", "en"))
    if isinstance(value, str) and "<" in value:
        return translate_markup(value, language)
    return translate(value, language)


def localized_dataframe(dataframe):
    language = resolve_language(st.session_state.get("aquasense_language", "en"))
    return translate_dataframe(dataframe, language)


#===== TAHAP 1: KONFIGURASI & BASIS DATA SEKUNDER =====

# Tahap ini mengatur identitas AquaSense, basis referensi hidrogeologi,
# konfigurasi antarmuka, dan database sekunder.


st.set_page_config(
    page_title="AquaSense | Groundwater Quality & Aquifer Analyzer",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.session_state.setdefault("aquasense_language", "en")
st.session_state["aquasense_language"] = resolve_language(
    st.session_state["aquasense_language"]
)

DATABASE_SEKUNDER = {
    "Standar pH": "6,5–8,5",
    "TDS < 500 mg/L": "Air tawar",
    "TDS 500–1500 mg/L": "Mineralisasi sedang/payau",
    "TDS > 1500 mg/L": "Mineralisasi tinggi",
    "EC < 750 µS/cm": "Mineralisasi relatif rendah",
    "EC 750–1500 µS/cm": "Mineralisasi sedang",
    "EC > 1500 µS/cm": "Mineralisasi tinggi",
    "Aluvium": "Porositas dan permeabilitas umumnya relatif tinggi; berpotensi menjadi akuifer bebas.",
    "Batupasir": "Memiliki porositas primer; dapat menjadi akuifer bebas, semi-tertekan, atau tertekan.",
    "Batugamping": "Memiliki porositas sekunder akibat pelarutan dan rekahan; TDS/EC dapat tinggi.",
    "Endapan Vulkanik": "Karakteristik bervariasi menurut material, pelapukan, rekahan, dan kompaksi.",
    "Akuifer Bebas": "Permukaan tekan sama dengan tekanan atmosfer; respons terhadap pengisian relatif langsung.",
    "Akuifer Semi-Tertekan": "Sebagian terisolasi oleh lapisan semipermeabel dan dapat memiliki tekanan hidraulik.",
    "Akuifer Tertekan": "Terletak di antara lapisan relatif kedap dan dapat menunjukkan tekanan artesian.",
    "Referensi": "WHO (2017), Guidelines for Drinking-water Quality; USGS, Groundwater resources and hydrogeology.",
}


def muat_css():
    """
    Tujuan: menerapkan tema visual AquaSense.
    Input: tidak ada.
    Hasil: stylesheet CSS disisipkan ke Streamlit.
    Hubungan tahap: mendukung konfigurasi antarmuka pada Tahap 1.
    """
    st.markdown(
        t("""
        <style>
        :root {
            color-scheme: light;
            --background-color: #edf3f7;
            --secondary-background-color: #f8fbfd;
            --text-color: #334155;
            --aqua-background: #edf3f7;
            --aqua-panel: #f8fbfd;
            --aqua-text: #334155;
            --aqua-muted: #64748b;
            --aqua-border: #d4e0e8;
            --aqua-nav-active: #dce8ef;
            --aqua-nav-hover: #e5eff4;
            --aqua-accent: #075985;
        }
        .stApp,
        [data-testid="stAppViewContainer"],
        [data-testid="stMain"] {
            background-color: var(--aqua-background);
            color: var(--aqua-text);
        }
        [data-testid="stHeader"] {
            background-color: var(--aqua-background);
        }
        [data-testid="stAppViewContainer"] h1,
        [data-testid="stAppViewContainer"] h2,
        [data-testid="stAppViewContainer"] h3,
        [data-testid="stAppViewContainer"] h4,
        [data-testid="stAppViewContainer"] [data-testid="stWidgetLabel"] p,
        [data-testid="stAppViewContainer"] [data-testid="stCaptionContainer"] p,
        [data-testid="stSidebar"] h1,
        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3,
        [data-testid="stSidebar"] h4,
        [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] p {
            color: var(--aqua-text);
        }
        [data-testid="stMetric"] {
            background: var(--aqua-panel);
            border: 1px solid var(--aqua-border);
            border-radius: 12px;
            padding: 12px;
            box-shadow: 0 2px 8px rgba(20, 93, 160, 0.06);
        }
        [data-testid="stMetric"] label,
        [data-testid="stMetric"] [data-testid="stMetricValue"] {
            color: var(--aqua-text);
        }
        [data-testid="stAlert"],
        [data-testid="stAlertContainer"] {
            background: var(--aqua-panel);
            border: 1px solid var(--aqua-border);
            color: var(--aqua-text);
        }
        [data-testid="stAlert"] p {
            color: var(--aqua-text);
        }
        .stDataFrameGlideDataEditor {
            --gdg-bg-cell: #f8fbfd !important;
            --gdg-bg-cell-medium: #edf3f7 !important;
            --gdg-bg-header: #e2edf3 !important;
            --gdg-bg-header-hovered: #d8e6ee !important;
            --gdg-bg-header-has-focus: #d8e6ee !important;
            --gdg-bg-group-header: #edf3f7 !important;
            --gdg-bg-group-header-hovered: #e5eff4 !important;
            --gdg-bg-bubble: #e2e8f0 !important;
            --gdg-bg-bubble-selected: #cbd5e1 !important;
            --gdg-text-dark: #1e293b !important;
            --gdg-text-medium: #475569 !important;
            --gdg-text-light: #64748b !important;
            --gdg-text-header: #334155 !important;
            --gdg-text-header-selected: #1e293b !important;
            --gdg-text-group-header: #475569 !important;
            --gdg-text-bubble: #475569 !important;
            --gdg-bg-search-result: rgba(14, 165, 233, 0.15) !important;
            --gdg-border-color: #d4e0e8 !important;
            --gdg-horizontal-border-color: #d4e0e8 !important;
            --gdg-bg-icon-header: rgba(51, 65, 85, 0.12) !important;
            --gdg-fg-icon-header: #475569 !important;
            --gdg-accent-color: #0284c7 !important;
            --gdg-accent-fg: #ffffff !important;
            --gdg-accent-light: rgba(14, 165, 233, 0.15) !important;
        }
        .aquasense-sidebar-brand {
            display: flex;
            align-items: center;
            gap: 10px;
            padding: 8px 8px 16px;
            margin-bottom: 14px;
            border-bottom: 1px solid var(--aqua-border);
        }
        .aquasense-sidebar-brand svg,
        .aquasense-dashboard-brand svg {
            display: block;
            flex: 0 0 auto;
        }
        .aquasense-sidebar-brand-copy {
            display: flex;
            flex-direction: column;
            min-width: 0;
        }
        .aquasense-sidebar-name {
            color: #0f172a;
            font-size: 1.12rem;
            font-weight: 700;
            letter-spacing: -0.02em;
            line-height: 1.1;
        }
        .aquasense-sidebar-tagline {
            color: #64748b;
            font-size: 0.72rem;
            line-height: 1.2;
            margin-top: 3px;
        }
        .aquasense-dashboard-brand {
            align-items: center;
            display: flex;
            gap: 14px;
            margin: 4px 0 2px;
        }
        .aquasense-dashboard-wordmark {
            color: #0f172a;
            font-size: 2.45rem;
            font-weight: 750;
            letter-spacing: -0.04em;
            line-height: 1.1;
            margin: 0;
        }
        .aquasense-dashboard-subtitle {
            color: #334155;
            font-size: 1.25rem;
            font-weight: 600;
            margin: 4px 0 0;
        }
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #e8f1f6 0%, #f1f6f9 100%);
            border-right: 1px solid var(--aqua-border);
        }
        [data-testid="stAppViewContainer"] input,
        [data-testid="stAppViewContainer"] textarea,
        [data-testid="stAppViewContainer"] [data-baseweb="select"] > div {
            background-color: var(--aqua-panel);
            color: var(--aqua-text);
            border-color: var(--aqua-border);
        }
        [data-testid="stAppViewContainer"] [data-testid="stBaseButton-secondary"] {
            background: var(--aqua-panel);
            color: var(--aqua-text);
            border-color: var(--aqua-border);
        }
        [data-testid="stSidebar"] div[class*="st-key-aquasense_nav_"] button {
            width: 100%;
            justify-content: flex-start;
            text-align: left;
            min-height: 40px;
            padding: 8px 12px;
            border: 1px solid transparent;
            border-radius: 9px;
            box-shadow: none;
            transition: background-color 0.15s ease, color 0.15s ease;
        }
        [data-testid="stSidebar"] div[class*="st-key-aquasense_nav_"] button > div,
        [data-testid="stSidebar"] div[class*="st-key-aquasense_nav_"] button > div > span {
            width: 100%;
            justify-content: flex-start;
        }
        [data-testid="stSidebar"] div[class*="st-key-aquasense_nav_"] button p {
            width: 100%;
            text-align: left;
        }
        [data-testid="stSidebar"] div[class*="st-key-aquasense_nav_"] [data-testid="stBaseButton-secondary"] {
            background: transparent;
            color: var(--aqua-text);
        }
        [data-testid="stSidebar"] div[class*="st-key-aquasense_nav_"] [data-testid="stBaseButton-primary"] {
            background: var(--aqua-nav-active);
            color: var(--aqua-text);
            border-color: transparent;
            font-weight: 600;
        }
        [data-testid="stSidebar"] div[class*="st-key-aquasense_nav_"] button:hover {
            background: var(--aqua-nav-hover);
            color: var(--aqua-text);
            border-color: transparent;
        }
        </style>
        """),
        unsafe_allow_html=True,
    )


def buat_logo_svg(ukuran, identitas):
    bentuk_tetes = (
        "M32 12 C25 22 17 31 17 40 C17 49 23.7 56 32 56 "
        "C40.3 56 47 49 47 40 C47 31 39 22 32 12 Z"
    )
    return (
        f"<svg xmlns='http://www.w3.org/2000/svg' width='{ukuran}' height='{ukuran}' "
        "viewBox='0 0 64 64' role='img' aria-label='Logo AquaSense'>"
        f"<defs><clipPath id='aquasense-drop-{identitas}'><path d='{bentuk_tetes}'/>"
        "</clipPath></defs>"
        "<path d='M32 4 C25 14 12 27 12 40 C12 52.15 20.95 62 32 62 "
        "C43.05 62 52 52.15 52 40 C52 27 39 14 32 4 Z' fill='#0f766e'/>"
        f"<path d='{bentuk_tetes}' fill='#38bdf8'/>"
        f"<g clip-path='url(#aquasense-drop-{identitas})'>"
        "<path d='M14 39 C22 34 28 44 36 39 C42 35 47 36 50 38 V58 H14 Z' "
        "fill='#a7f3d0'/>"
        "<path d='M14 46 C22 41 29 52 37 46 C43 42 48 43 50 45 V59 H14 Z' "
        "fill='#0f766e'/>"
        "<path d='M14 52 C22 48 28 57 37 52 C43 49 48 49 50 51 V60 H14 Z' "
        "fill='#115e59'/>"
        "</g>"
        "<path d='M25 25 C22.5 29 20.5 33 20 36' fill='none' stroke='#e0f2fe' "
        "stroke-linecap='round' stroke-width='2.5' opacity='.9'/>"
        "</svg>"
    )


def pilih_halaman(menu):
    st.session_state["aquasense_navigation"] = menu


def ikon_dashboard(nama):
    path_svg = {
        "database": (
            "<ellipse cx='12' cy='5' rx='8' ry='3'/>"
            "<path d='M4 5v6c0 1.7 3.6 3 8 3s8-1.3 8-3V5'/>"
            "<path d='M4 11v6c0 1.7 3.6 3 8 3s8-1.3 8-3v-6'/>"
        ),
        "clean": (
            "<path d='m4 20 9.5-9.5'/>"
            "<path d='m14 4 1.3 3.7L19 9l-3.7 1.3L14 14l-1.3-3.7L9 9l3.7-1.3L14 4Z'/>"
            "<path d='m5 3 .8 2.2L8 6l-2.2.8L5 9l-.8-2.2L2 6l2.2-.8L5 3Z'/>"
        ),
        "chart": (
            "<path d='M4 19V5'/>"
            "<path d='M4 19h17'/>"
            "<path d='m7 15 4-4 3 2 6-7'/>"
            "<path d='M16 6h4v4'/>"
        ),
        "map": (
            "<path d='M3 6.5 9 4l6 2.5L21 4v13.5L15 20l-6-2.5L3 20V6.5Z'/>"
            "<path d='M9 4v13.5M15 6.5V20'/>"
        ),
        "drop": (
            "<path d='M12 3.5S5.5 11 5.5 15.5a6.5 6.5 0 0 0 13 0C18.5 11 12 3.5 12 3.5Z'/>"
            "<path d='M9 16a3 3 0 0 0 3 3'/>"
        ),
        "layers": (
            "<path d='m12 3 9 5-9 5-9-5 9-5Z'/>"
            "<path d='m3 12 9 5 9-5M3 16l9 5 9-5'/>"
        ),
        "book": (
            "<path d='M4 5.5A2.5 2.5 0 0 1 6.5 3H20v16H6.5A2.5 2.5 0 0 0 4 21V5.5Z'/>"
            "<path d='M4 17.5A2.5 2.5 0 0 1 6.5 15H20M8 7h8'/>"
        ),
        "download": (
            "<path d='M12 3v12'/>"
            "<path d='m7 10 5 5 5-5'/>"
            "<path d='M4 17v4h16v-4'/>"
        ),
        "upload": (
            "<path d='M12 16V4'/>"
            "<path d='m7 9 5-5 5 5'/>"
            "<path d='M4 16v4h16v-4'/>"
        ),
        "check": (
            "<path d='m5 12 4 4L19 6'/>"
            "<path d='M21 12a9 9 0 1 1-4-7.5'/>"
        ),
        "flow": (
            "<circle cx='6' cy='7' r='2'/>"
            "<circle cx='18' cy='17' r='2'/>"
            "<path d='M8 7h4a4 4 0 0 1 4 4v2a4 4 0 0 0 4 4'/>"
            "<path d='m17 14 3 3-3 3'/>"
        ),
        "grid": (
            "<rect x='4' y='4' width='6' height='6' rx='1'/>"
            "<rect x='14' y='4' width='6' height='6' rx='1'/>"
            "<rect x='4' y='14' width='6' height='6' rx='1'/>"
            "<rect x='14' y='14' width='6' height='6' rx='1'/>"
        ),
        "book-check": (
            "<path d='M4 5.5A2.5 2.5 0 0 1 6.5 3H20v16H6.5A2.5 2.5 0 0 0 4 21V5.5Z'/>"
            "<path d='M4 17.5A2.5 2.5 0 0 1 6.5 15H20M8 8h6'/>"
            "<path d='m14 11 2 2 4-4'/>"
        ),
    }
    return (
        "<svg aria-hidden='true' viewBox='0 0 24 24' fill='none' "
        "stroke='currentColor' stroke-width='1.7' stroke-linecap='round' "
        "stroke-linejoin='round'>"
        f"{path_svg[nama]}</svg>"
    )


def render_dashboard_landing():
    fitur = [
        ("Data Management", "database", "Import, validate, and manage groundwater data."),
        ("Data Cleaning", "clean", "Prepare datasets by handling gaps and invalid values."),
        ("Statistical Analysis", "chart", "Explore parameters with statistics and charts."),
        ("Spatial Visualization", "map", "Map parameters and interpolate spatial surfaces."),
        ("Hydrogeological Interpretation", "drop", "Interpret groundwater characteristics and conditions."),
        ("Reference Database", "book", "Browse scientific references and supporting guidance."),
        ("Data Export", "download", "Download maps, charts, and results for reporting."),
    ]
    langkah = [
        ("01", "upload", "Upload Data", "Import groundwater measurement data into AquaSense."),
        ("02", "check", "Data Preparation", "Clean, validate, and organize the dataset."),
        ("03", "chart", "Data Analysis", "Perform statistical and hydrogeological analysis."),
        ("04", "map", "Spatial Visualization", "Generate spatial maps and interpolated distributions."),
        ("05", "download", "Export Results", "Download maps, graphs, and analytical outputs."),
    ]
    alasan = [
        ("layers", "Integrated Workflow", "Combines data management, statistical analysis, and spatial visualization in one platform."),
        ("map", "Spatial Understanding", "Explore parameter distributions through spatial mapping."),
        ("flow", "Data-Driven Interpretation", "Ground hydrogeological interpretation in actual measurement data."),
        ("book-check", "Research Support", "Download visualizations and analytical outputs for academic work."),
    ]
    cards_fitur = "".join(
        (
            "<article class='as-feature-card'>"
            f"<div class='as-icon-box'>{ikon_dashboard(icon)}</div>"
            f"<h3>{escape(t(title))}</h3><p>{escape(t(description))}</p></article>"
        )
        for title, icon, description in fitur
    )
    cards_langkah = "".join(
        (
            "<article class='as-step'>"
            f"<span class='as-step-number'>{number}</span>"
            f"<div class='as-step-icon'>{ikon_dashboard(icon)}</div>"
            f"<h3>{escape(t(title))}</h3><p>{escape(t(description))}</p></article>"
        )
        for number, icon, title, description in langkah
    )
    cards_alasan = "".join(
        (
            "<article class='as-value-card'>"
            f"<div class='as-icon-box'>{ikon_dashboard(icon)}</div>"
            f"<h3>{escape(t(title))}</h3><p>{escape(t(description))}</p></article>"
        )
        for icon, title, description in alasan
    )
    logo_hero = buat_logo_svg(44, "dashboard-hero")
    logo_footer = buat_logo_svg(38, "dashboard-footer")
    tahun_sekarang = datetime.now().year

    with st.container(key="aquasense_landing"):
        st.markdown(
            t("""
            <style>
            .st-key-aquasense_landing {
                --as-ink: #123b39;
                --as-ink-strong: #0c2928;
                --as-muted: #526b6a;
                --as-teal: #0f766e;
                --as-blue: #168aad;
                --as-mint: #dff4e9;
                --as-line: #dce9e5;
                --as-paper: #ffffff;
                color: var(--as-ink);
                font-family: Inter, ui-sans-serif, system-ui, -apple-system, "Segoe UI", sans-serif;
                padding: 4px 0 28px;
            }
            .st-key-aquasense_landing .st-key-dashboard_hero {
                align-items: center;
                background: linear-gradient(115deg, #f8fcfa 0%, #edf8f5 54%, #e8f4f4 100%);
                border: 1px solid #dfebe7;
                border-radius: 26px; min-height: 390px; overflow: hidden;
                padding: clamp(24px, 4vw, 54px);
            }
            .st-key-aquasense_landing .as-hero-copy { max-width: 620px; }
            .st-key-aquasense_landing .as-brand-line {
                align-items: center; display: flex; gap: 12px; margin-bottom: 24px;
            }
            .st-key-aquasense_landing .as-brand-line svg { height: 44px; width: 44px; }
            .st-key-aquasense_landing .as-brand-name {
                color: var(--as-ink-strong); font-size: 1.36rem; font-weight: 750;
                letter-spacing: -.035em;
            }
            .st-key-aquasense_landing .as-product-label {
                color: var(--as-teal); display: inline-flex; font-size: .73rem;
                font-weight: 700; letter-spacing: .11em; margin-bottom: 15px;
                text-transform: uppercase;
            }
            .st-key-aquasense_landing .as-hero-copy h1 {
                color: var(--as-ink-strong); font-size: clamp(2.35rem, 4.3vw, 4rem);
                font-weight: 720; letter-spacing: -.055em; line-height: 1.04;
                margin: 0 0 20px; max-width: 680px;
            }
            .st-key-aquasense_landing .as-hero-copy > p {
                color: #435d5b; font-size: 1.02rem; line-height: 1.75;
                margin: 0; max-width: 640px;
            }
            .st-key-aquasense_landing .as-hero-art {
                align-items: center; display: flex; justify-content: center;
                min-width: 0; width: 100%;
            }
            .st-key-aquasense_landing .as-hero-art svg {
                display: block; height: auto; max-height: 380px; max-width: 560px; width: 100%;
            }
            .st-key-aquasense_landing .st-key-dashboard_explore button,
            .st-key-aquasense_landing .st-key-dashboard_get_started button {
                background: #0f766e; border: 1px solid #0f766e; border-radius: 10px;
                color: #fff; font-weight: 650; min-height: 44px;
                transition: background .16s ease, transform .16s ease;
            }
            .st-key-aquasense_landing .st-key-dashboard_explore button:hover,
            .st-key-aquasense_landing .st-key-dashboard_get_started button:hover {
                background: #115e59; border-color: #115e59; color: #fff;
                transform: translateY(-1px);
            }
            .st-key-aquasense_landing .as-anchor-button {
                align-items: center; background: #fff; border: 1px solid #b9d1ca;
                border-radius: 10px; color: #174e49; display: inline-flex;
                font-size: .92rem; font-weight: 650; justify-content: center;
                min-height: 44px; padding: 0 15px; text-decoration: none;
                transition: background .16s ease, border-color .16s ease;
                width: 100%;
            }
            .st-key-aquasense_landing .as-anchor-button:hover {
                background: #f0faf6; border-color: #6ca99d; color: #123b39;
            }
            .st-key-aquasense_landing .as-section {
                margin: 68px auto 0; max-width: 1180px; scroll-margin-top: 24px;
            }
            .st-key-aquasense_landing .as-section-heading {
                margin: 0 auto 30px; max-width: 750px; text-align: center;
            }
            .st-key-aquasense_landing .as-eyebrow {
                color: var(--as-teal); font-size: .72rem; font-weight: 750;
                letter-spacing: .13em; margin-bottom: 9px; text-transform: uppercase;
            }
            .st-key-aquasense_landing .as-section h2 {
                color: var(--as-ink-strong); font-size: clamp(1.75rem, 2.8vw, 2.35rem);
                font-weight: 700; letter-spacing: -.04em; line-height: 1.16;
                margin: 0 0 12px;
            }
            .st-key-aquasense_landing .as-section-heading p,
            .st-key-aquasense_landing .as-about-copy p {
                color: var(--as-muted); font-size: .98rem; line-height: 1.75; margin: 0;
            }
            .st-key-aquasense_landing .as-about {
                align-items: center; background: #fff; border: 1px solid var(--as-line);
                border-radius: 20px; display: grid; gap: 42px;
                grid-template-columns: minmax(230px, .75fr) minmax(0, 1.4fr);
                padding: clamp(24px, 4vw, 42px);
            }
            .st-key-aquasense_landing .as-about-visual {
                background: linear-gradient(150deg, #e8f6f1, #edf7f9);
                border: 1px solid #d5eae2; border-radius: 17px;
                min-height: 205px; padding: 22px;
            }
            .st-key-aquasense_landing .as-about-visual h3 {
                color: var(--as-ink); font-size: .9rem; margin: 0 0 19px;
            }
            .st-key-aquasense_landing .as-flow-row {
                align-items: center; display: flex; gap: 8px; justify-content: space-between;
            }
            .st-key-aquasense_landing .as-flow-node {
                align-items: center; background: #fff; border: 1px solid #d9e8e3;
                border-radius: 12px; color: #176f67; display: flex; flex: 1;
                flex-direction: column; font-size: .7rem; font-weight: 650;
                gap: 9px; justify-content: center; min-height: 86px; text-align: center;
            }
            .st-key-aquasense_landing .as-flow-node svg,
            .st-key-aquasense_landing .as-flow-arrow svg {
                height: 22px; width: 22px;
            }
            .st-key-aquasense_landing .as-flow-arrow { color: #6da89b; flex: 0 0 auto; }
            .st-key-aquasense_landing .as-about-copy h2 {
                color: var(--as-ink-strong); font-size: 1.9rem; letter-spacing: -.04em;
                margin: 0 0 14px;
            }
            .st-key-aquasense_landing .as-feature-grid {
                display: grid; gap: 14px; grid-template-columns: repeat(4, minmax(0, 1fr));
            }
            .st-key-aquasense_landing .as-feature-card,
            .st-key-aquasense_landing .as-value-card {
                background: #fff; border: 1px solid var(--as-line); border-radius: 15px;
                min-width: 0; padding: 20px 19px; transition: border-color .16s ease,
                box-shadow .16s ease, transform .16s ease;
            }
            .st-key-aquasense_landing .as-feature-card:hover,
            .st-key-aquasense_landing .as-value-card:hover {
                border-color: #bddbd1; box-shadow: 0 8px 22px rgba(17, 81, 72, .07);
                transform: translateY(-2px);
            }
            .st-key-aquasense_landing .as-icon-box {
                align-items: center; background: #e9f6f1; border-radius: 11px;
                color: #0f766e; display: flex; height: 42px; justify-content: center;
                margin-bottom: 15px; width: 42px;
            }
            .st-key-aquasense_landing .as-icon-box svg { height: 22px; width: 22px; }
            .st-key-aquasense_landing .as-feature-card h3,
            .st-key-aquasense_landing .as-value-card h3 {
                color: var(--as-ink); font-size: .98rem; font-weight: 680;
                line-height: 1.35; margin: 0 0 8px;
            }
            .st-key-aquasense_landing .as-feature-card p,
            .st-key-aquasense_landing .as-value-card p {
                color: var(--as-muted); font-size: .83rem; line-height: 1.55; margin: 0;
            }
            .st-key-aquasense_landing .as-step-grid {
                display: grid; gap: 12px; grid-template-columns: repeat(6, minmax(0, 1fr));
                position: relative;
            }
            .st-key-aquasense_landing .as-step-grid::before {
                background: #c9ded7; content: ""; height: 1px; left: 7%; position: absolute;
                right: 7%; top: 24px;
            }
            .st-key-aquasense_landing .as-step {
                position: relative; text-align: center; z-index: 1;
            }
            .st-key-aquasense_landing .as-step-number {
                align-items: center; background: #e7f4ef; border: 1px solid #cce4d9;
                border-radius: 50%; color: #0f766e; display: inline-flex; font-size: .7rem;
                font-weight: 750; height: 42px; justify-content: center; width: 42px;
            }
            .st-key-aquasense_landing .as-step-icon {
                color: #177d74; height: 27px; margin: 14px auto 8px; width: 27px;
            }
            .st-key-aquasense_landing .as-step-icon svg { height: 25px; width: 25px; }
            .st-key-aquasense_landing .as-step h3 {
                color: var(--as-ink); font-size: .88rem; line-height: 1.3; margin: 0 0 6px;
            }
            .st-key-aquasense_landing .as-step p {
                color: var(--as-muted); font-size: .75rem; line-height: 1.5; margin: 0;
            }
            .st-key-aquasense_landing .as-parameters {
                display: grid; gap: 16px; grid-template-columns: repeat(2, minmax(0, 1fr));
            }
            .st-key-aquasense_landing .as-parameter-group {
                background: #fff; border: 1px solid var(--as-line); border-radius: 16px;
                padding: 22px;
            }
            .st-key-aquasense_landing .as-parameter-group h3 {
                color: var(--as-ink); font-size: .95rem; margin: 0 0 15px;
            }
            .st-key-aquasense_landing .as-chip-list {
                display: flex; flex-wrap: wrap; gap: 8px;
            }
            .st-key-aquasense_landing .as-chip {
                background: #eff8f4; border: 1px solid #d8ebe2; border-radius: 999px;
                color: #285d56; font-size: .78rem; font-weight: 600; padding: 7px 11px;
            }
            .st-key-aquasense_landing .as-parameter-note {
                color: #69807d; font-size: .76rem; line-height: 1.5; margin: 14px 0 0;
            }
            .st-key-aquasense_landing .as-value-grid {
                display: grid; gap: 14px; grid-template-columns: repeat(4, minmax(0, 1fr));
            }
            .st-key-aquasense_landing .st-key-dashboard_cta {
                background: linear-gradient(110deg, #0d5550, #126f68);
                border-radius: 20px; color: #fff; margin-top: 68px;
                padding: 27px 30px;
            }
            .st-key-aquasense_landing .as-cta-content h2 {
                color: #fff; font-size: clamp(1.55rem, 2.6vw, 2.05rem);
                letter-spacing: -.04em; margin: 0 0 7px;
            }
            .st-key-aquasense_landing .as-cta-content p {
                color: #d8efea; line-height: 1.6; margin: 0; max-width: 690px;
            }
            .st-key-aquasense_landing .st-key-dashboard_get_started button {
                background: #fff; border-color: #fff; color: #12534d;
                min-width: 160px;
            }
            .st-key-aquasense_landing .st-key-dashboard_get_started button:hover {
                background: #e8f5f0; border-color: #e8f5f0; color: #123b39;
            }
            .st-key-aquasense_landing .as-footer {
                align-items: center; border-top: 1px solid var(--as-line);
                color: var(--as-muted); display: flex; gap: 22px;
                justify-content: space-between; margin-top: 44px; padding: 22px 4px 0;
            }
            .st-key-aquasense_landing .as-footer-brand {
                align-items: center; color: var(--as-ink); display: flex; gap: 10px;
                font-size: .98rem; font-weight: 700;
            }
            .st-key-aquasense_landing .as-footer-brand svg { height: 38px; width: 38px; }
            .st-key-aquasense_landing .as-footer-copy {
                font-size: .78rem; line-height: 1.55; max-width: 580px;
            }
            .st-key-aquasense_landing .as-footer-copyright {
                flex: 0 0 auto; font-size: .76rem; text-align: right;
            }
            .st-key-aquasense_landing a:focus-visible,
            .st-key-aquasense_landing button:focus-visible {
                outline: 3px solid #7dd3c7; outline-offset: 3px;
            }
            @media (max-width: 1100px) {
                .st-key-aquasense_landing .as-feature-grid,
                .st-key-aquasense_landing .as-value-grid {
                    grid-template-columns: repeat(2, minmax(0, 1fr));
                }
                .st-key-aquasense_landing .as-step-grid {
                    grid-template-columns: repeat(3, minmax(0, 1fr)); row-gap: 24px;
                }
                .st-key-aquasense_landing .as-step-grid::before { display: none; }
            }
            @media (max-width: 720px) {
                .st-key-aquasense_landing { padding-top: 0; }
                .st-key-aquasense_landing .st-key-dashboard_hero {
                    border-radius: 18px; padding: 24px;
                }
                .st-key-aquasense_landing .st-key-dashboard_hero [data-testid="stHorizontalBlock"],
                .st-key-aquasense_landing .st-key-dashboard_cta [data-testid="stHorizontalBlock"] {
                    flex-direction: column;
                }
                .st-key-aquasense_landing .st-key-dashboard_hero [data-testid="stColumn"],
                .st-key-aquasense_landing .st-key-dashboard_cta [data-testid="stColumn"] {
                    flex: 1 1 100% !important; max-width: 100% !important; width: 100% !important;
                }
                .st-key-aquasense_landing .as-brand-line { margin-bottom: 18px; }
                .st-key-aquasense_landing .as-section { margin-top: 48px; }
                .st-key-aquasense_landing .as-about,
                .st-key-aquasense_landing .as-parameters { grid-template-columns: 1fr; }
                .st-key-aquasense_landing .as-about { gap: 22px; }
                .st-key-aquasense_landing .as-step-grid {
                    grid-template-columns: repeat(2, minmax(0, 1fr));
                }
                .st-key-aquasense_landing .st-key-dashboard_cta { padding: 24px; }
                .st-key-aquasense_landing .as-footer {
                    align-items: flex-start; flex-direction: column; gap: 12px;
                }
                .st-key-aquasense_landing .as-footer-copyright { text-align: left; }
            }
            @media (max-width: 440px) {
                .st-key-aquasense_landing .as-feature-grid,
                .st-key-aquasense_landing .as-value-grid { grid-template-columns: 1fr; }
                .st-key-aquasense_landing .as-flow-row { gap: 4px; }
                .st-key-aquasense_landing .as-flow-node { font-size: .62rem; }
            }
            </style>
            """),
            unsafe_allow_html=True,
        )

        with st.container(key="dashboard_hero"):
            hero_columns = st.columns(
                [1.08, 0.92], gap="large", vertical_alignment="center"
            )
            with hero_columns[0]:
                st.markdown(
                t(f"""
                <section class="as-hero-copy">
                  <div class="as-brand-line">{logo_hero}<span class="as-brand-name">AquaSense</span></div>
                  <div class="as-product-label">Groundwater analytics platform</div>
                  <h1>Understand Your Groundwater,<br>Through Data.</h1>
                  <p>AquaSense is an integrated groundwater analytics platform designed to transform field measurements into meaningful hydrogeological insights through data analysis, spatial visualization, and geological integration.</p>
                </section>
                """),
                unsafe_allow_html=True,
                )
                hero_actions = st.columns([1.05, 1], gap="small")
                with hero_actions[0]:
                    st.button(
                        t("Explore AquaSense"),
                        key="dashboard_explore",
                        type="primary",
                        width="stretch",
                        on_click=pilih_halaman,
                        args=("📁 Data Management",),
                    )
                with hero_actions[1]:
                    st.markdown(
                        t("<a class='as-anchor-button' href='#core-features-section'>Discover Features</a>"),
                        unsafe_allow_html=True,
                    )
            with hero_columns[1]:
                st.markdown(
                t("""
                <div class="as-hero-art" role="img" aria-label="Hydrogeology cross-section showing groundwater flow through layered aquifers">
                  <svg viewBox="0 0 600 430" xmlns="http://www.w3.org/2000/svg">
                    <defs>
                      <linearGradient id="as-sky" x1="0" x2="1" y1="0" y2="1">
                        <stop offset="0" stop-color="#f8ffff"/><stop offset="1" stop-color="#dff2ee"/>
                      </linearGradient>
                      <linearGradient id="as-aquifer" x1="0" x2="0" y1="0" y2="1">
                        <stop offset="0" stop-color="#83d5d0"/><stop offset="1" stop-color="#50aeb0"/>
                      </linearGradient>
                      <marker id="as-arrow" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
                        <path d="M0 0 6 3 0 6" fill="none" stroke="#087e82" stroke-width="1.4"/>
                      </marker>
                      <clipPath id="as-clip"><rect x="28" y="24" width="544" height="378" rx="22"/></clipPath>
                    </defs>
                    <rect x="18" y="14" width="564" height="398" rx="24" fill="#d7eae5" opacity=".58"/>
                    <g clip-path="url(#as-clip)">
                      <rect x="28" y="24" width="544" height="378" fill="url(#as-sky)"/>
                      <circle cx="485" cy="82" r="34" fill="#d8efe8"/>
                      <path d="M28 178 C104 171 145 185 209 168 C274 151 319 177 370 165 C431 151 489 174 572 157 V402 H28Z" fill="#b9a887"/>
                      <path d="M28 214 C115 207 157 226 231 204 C298 184 338 212 401 199 C461 187 514 207 572 191 V280 C489 294 440 274 378 289 C315 304 258 279 199 300 C128 324 81 296 28 309Z" fill="#d0bea0"/>
                      <path d="M28 309 C99 295 142 322 203 300 C264 278 320 301 379 285 C447 266 508 291 572 277 V354 C494 370 436 350 374 367 C303 385 241 357 182 378 C122 398 72 379 28 389Z" fill="url(#as-aquifer)"/>
                      <path d="M28 354 C101 343 147 366 207 346 C271 325 325 350 385 336 C454 320 508 346 572 329 V402 H28Z" fill="#778c80"/>
                      <path d="M28 179 C104 172 145 186 209 169 C274 152 319 178 370 166 C431 152 489 175 572 158" fill="none" stroke="#477a55" stroke-width="5"/>
                      <path d="M55 272 C145 260 195 281 278 261 C365 241 433 263 542 243" fill="none" stroke="#087e82" stroke-dasharray="7 7" stroke-width="2.5"/>
                      <path d="M96 331 C160 320 214 330 274 319" fill="none" marker-end="url(#as-arrow)" stroke="#087e82" stroke-width="3"/>
                      <path d="M302 323 C360 312 409 319 468 305" fill="none" marker-end="url(#as-arrow)" stroke="#087e82" stroke-width="3"/>
                      <path d="M178 111 C175 139 172 165 169 196" fill="none" stroke="#49656a" stroke-dasharray="4 5" stroke-width="2"/>
                      <path d="M169 196v70" stroke="#324f52" stroke-width="9"/>
                      <path d="M162 263h14" stroke="#324f52" stroke-width="3"/>
                      <path d="M177 106v91" stroke="#324f52" stroke-width="5"/>
                      <path d="M161 196h32" stroke="#324f52" stroke-width="4"/>
                      <path d="M170 265v71" stroke="#fff" stroke-width="4"/>
                      <circle cx="169" cy="334" r="6" fill="#eafffb" stroke="#0f766e" stroke-width="2"/>
                      <path d="M430 99 C427 124 425 147 422 169" fill="none" stroke="#49656a" stroke-dasharray="4 5" stroke-width="2"/>
                      <path d="M422 168v78" stroke="#324f52" stroke-width="8"/>
                      <path d="M414 245h16" stroke="#324f52" stroke-width="3"/>
                      <path d="M423 246v73" stroke="#fff" stroke-width="4"/>
                      <circle cx="422" cy="317" r="6" fill="#eafffb" stroke="#0f766e" stroke-width="2"/>
                      <g font-family="Inter, Arial, sans-serif" font-size="12" font-weight="600">
                        <rect x="52" y="54" width="144" height="30" rx="15" fill="#fff" opacity=".92"/>
                        <text x="67" y="73" fill="#275b53">Recharge area</text>
                        <rect x="365" y="218" width="142" height="29" rx="14" fill="#fff" opacity=".92"/>
                        <text x="380" y="237" fill="#275b53">Water table</text>
                        <rect x="321" y="370" width="175" height="27" rx="13" fill="#f3fffd" opacity=".96"/>
                        <text x="337" y="388" fill="#145a5c">Confined aquifer</text>
                        <text x="49" y="246" fill="#6c5e48">Permeable sediments</text>
                        <text x="50" y="393" fill="#f5f5ee">Low-permeability layer</text>
                      </g>
                    </g>
                    <rect x="28" y="24" width="544" height="378" rx="22" fill="none" stroke="#c7ddd5" stroke-width="1.5"/>
                  </svg>
                </div>
                """),
                unsafe_allow_html=True,
                )

        st.markdown(
            t("""
            <section class="as-section">
              <div class="as-about">
                <div class="as-about-visual">
                  <h3>From field data to clearer understanding</h3>
                  <div class="as-flow-row">
                    <div class="as-flow-node">""" + ikon_dashboard("database") + """<span>Measurements</span></div>
                    <div class="as-flow-arrow">""" + ikon_dashboard("flow") + """</div>
                    <div class="as-flow-node">""" + ikon_dashboard("chart") + """<span>Analysis</span></div>
                    <div class="as-flow-arrow">""" + ikon_dashboard("flow") + """</div>
                    <div class="as-flow-node">""" + ikon_dashboard("map") + """<span>Insights</span></div>
                  </div>
                </div>
                <div class="as-about-copy">
                  <div class="as-eyebrow">A platform for groundwater research</div>
                  <h2>About AquaSense</h2>
                  <p>AquaSense is developed to support groundwater data processing and hydrogeological interpretation through an integrated analytical environment. The application combines groundwater quality analysis, spatial data visualization, statistical methods, and geological information to provide a more comprehensive understanding of groundwater systems.</p>
                </div>
              </div>
            </section>

            <section class="as-section" id="core-features-section">
              <div class="as-section-heading">
                <div class="as-eyebrow">One connected workspace</div>
                <h2>Core Features</h2>
                <p>Tools to move from measured groundwater data to interpretable maps and research outputs.</p>
              </div>
              <div class="as-feature-grid">
            """ + cards_fitur + """
              </div>
            </section>

            <section class="as-section">
              <div class="as-section-heading">
                <div class="as-eyebrow">A clear, repeatable process</div>
                <h2>How It Works</h2>
                <p>A guided workflow keeps data preparation, analysis, and reporting in one place.</p>
              </div>
              <div class="as-step-grid">
            """ + cards_langkah + """
              </div>
            </section>

            <section class="as-section">
              <div class="as-section-heading">
                <div class="as-eyebrow">Explore supported measurements</div>
                <h2>Supported Parameters</h2>
                <p>Available fields depend on the active dataset and its valid measurements.</p>
              </div>
              <div class="as-parameters">
                <article class="as-parameter-group">
                  <h3>Groundwater Quality</h3>
                  <div class="as-chip-list">
                    <span class="as-chip">pH</span>
                    <span class="as-chip">Electrical Conductivity (EC)</span>
                    <span class="as-chip">Total Dissolved Solids (TDS)</span>
                    <span class="as-chip">Temperature</span>
                  </div>
                </article>
                <article class="as-parameter-group">
                  <h3>Aquifer Characteristics</h3>
                  <div class="as-chip-list">
                    <span class="as-chip">Hydraulic Conductivity (K)</span>
                    <span class="as-chip">Transmissivity (T), when provided</span>
                    <span class="as-chip">Groundwater Level / MAT</span>
                    <span class="as-chip">Aquifer Thickness</span>
                    <span class="as-chip">Other recognized numeric aquifer fields</span>
                  </div>
                  <p class="as-parameter-note">Additional numeric aquifer properties are available when present in the dataset and recognized by the application.</p>
                </article>
              </div>
            </section>

            <section class="as-section">
              <div class="as-section-heading">
                <div class="as-eyebrow">Built for practical analysis</div>
                <h2>Why AquaSense?</h2>
              </div>
              <div class="as-value-grid">
            """ + cards_alasan + """
              </div>
            </section>
            """),
            unsafe_allow_html=True,
        )

        with st.container(key="dashboard_cta"):
            cta_columns = st.columns([1.5, 0.55], vertical_alignment="center")
            with cta_columns[0]:
                st.markdown(
                    t("""
                    <div class="as-cta-content">
                    <h2>Ready to Explore Your Groundwater Data?</h2>
                    <p>Start transforming groundwater measurements into meaningful hydrogeological insights with AquaSense.</p>
                    </div>
                    """),
                    unsafe_allow_html=True,
                )
            with cta_columns[1]:
                st.button(
                    t("Get Started"),
                    key="dashboard_get_started",
                    type="primary",
                    width="stretch",
                    on_click=pilih_halaman,
                    args=("📁 Data Management",),
                )

        st.markdown(
            t(f"""
            <footer class="as-footer">
              <div class="as-footer-brand">{logo_footer}<span>AquaSense</span></div>
              <div class="as-footer-copy">
                <strong>Understand Your Groundwater, Through Data.</strong><br>
                Groundwater quality analysis, spatial visualization, and geological integration in one research-focused platform.
              </div>
              <div class="as-footer-copyright">© {tahun_sekarang} AquaSense</div>
            </footer>
            """),
            unsafe_allow_html=True,
        )


def validasi_dataframe(df):
    """
    Tujuan: memeriksa kelengkapan kolom dan jenis tipe data.
    Input: DataFrame mentah atau hasil upload.
    Hasil: tuple status kelayakan dan daftar pesan kesalahan.
    Hubungan tahap: fungsi validasi awal pada Tahap 3 dan pembuka alur Tahap 1.
    """
    kolom_wajib = daftar_kolom_wajib()
    pesan = []
    hilang = [kolom for kolom in kolom_wajib if kolom not in df.columns]
    if hilang:
        pesan.append("Kolom wajib tidak ditemukan: " + ", ".join(hilang))
    if df.empty:
        pesan.append("Dataset kosong.")
    return len(pesan) == 0, pesan


def daftar_kolom_wajib():
    """
    Tujuan: menyediakan daftar tunggal kolom yang menjadi kontrak data aplikasi.
    Input: tidak ada.
    Hasil: list nama kolom wajib dalam Bahasa Indonesia.
    Hubungan tahap: digunakan bersama validasi pada Tahap 3 dan pemrosesan semua tahap.
    """
    return [
        "ID_Sumur", "Latitude", "Longitude", "Elevasi_m", "pH",
        "TDS_mgL", "EC_uScm", "Temperatur_C", "Kedalaman_MAT_m",
        "Elevasi_MAT_m", "Litologi", "Jenis_Akuifer",
        "Ketebalan_Akuifer_m", "Konduktivitas_Hidraulik_m_hari",
    ]


muat_css()


#===== TAHAP 2: INPUT & GENERASI DATASET HIDROGEOLOGI =====

# Tahap ini menghasilkan dataset sintetis, menerima data upload, menyimpan
# dataset ke session state, dan menyediakan template serta pratinjau.


def buat_dataset_sintetik():
    """
    Tujuan: menghasilkan 40 titik sumur sintetis yang memiliki hubungan hidrogeologi.
    Input: parameter acak internal yang tidak membutuhkan input pengguna.
    Hasil: DataFrame dengan kolom wajib, missing value, dan satu baris duplikat.
    Hubungan tahap: menjadi sumber bawaan pada Tahap 2 dan ditangani Tahap 3.
    """
    rng = np.random.default_rng(2024)
    jumlah = 40
    longitude = rng.uniform(106.72, 106.88, jumlah)
    latitude = rng.uniform(-6.28, -6.14, jumlah)
    elevasi = rng.uniform(18, 110, jumlah)
    litologi = rng.choice(
        ["Aluvium", "Batupasir", "Batugamping", "Endapan Vulkanik"],
        jumlah,
        p=[0.38, 0.27, 0.20, 0.15],
    )

    kedalaman_akuifer = {"Aluvium": (1.5, 8.5), "Batupasir": (4.0, 18.0),
                         "Batugamping": (8.0, 25.0), "Endapan Vulkanik": (6.0, 22.0)}
    konduktivitas_akuifer = {"Aluvium": (2.0, 12.0), "Batupasir": (0.5, 5.0),
                             "Batugamping": (0.1, 3.0), "Endapan Vulkanik": (0.05, 2.5)}
    jenis_akuifer = rng.choice(
        ["Akuifer Bebas", "Akuifer Semi-Tertekan", "Akuifer Tertekan"],
        jumlah,
        p=[0.48, 0.32, 0.20],
    )

    kedalaman_mat = np.empty(jumlah)
    tds = np.empty(jumlah)
    ec = np.empty(jumlah)
    ketebalan = np.empty(jumlah)
    konduktivitas = np.empty(jumlah)
    ph = np.empty(jumlah)
    temperatur = np.empty(jumlah)

    for i, (batuan, akuifer) in enumerate(zip(litologi, jenis_akuifer)):
        kedalaman_min, kedalaman_max = kedalaman_akuifer[batuan]
        kedalaman_mat[i] = rng.uniform(kedalaman_min, kedalaman_max)
        ketebalan[i] = rng.uniform(6, 38)
        k_min, k_max = konduktivitas_akuifer[batuan]
        konduktivitas[i] = rng.uniform(k_min, k_max)
        if batuan == "Batugamping":
            tds[i] = rng.uniform(900, 2300)
        elif batuan == "Aluvium":
            tds[i] = rng.uniform(180, 1250)
        elif batuan == "Batupasir":
            tds[i] = rng.uniform(300, 1600)
        else:
            tds[i] = rng.uniform(250, 1450)
        ec[i] = tds[i] * rng.uniform(1.35, 1.75)
        ph[i] = rng.normal(7.35 if akuifer != "Akuifer Tertekan" else 7.55, 0.35)
        temperatur[i] = rng.normal(27.5, 1.2)

    elevasi_mat = elevasi - kedalaman_mat
    df = pd.DataFrame({
        "ID_Sumur": [f"SW-{i + 1:03d}" for i in range(jumlah)],
        "Latitude": latitude,
        "Longitude": longitude,
        "Elevasi_m": elevasi,
        "pH": ph,
        "TDS_mgL": tds,
        "EC_uScm": ec,
        "Temperatur_C": temperatur,
        "Kedalaman_MAT_m": kedalaman_mat,
        "Elevasi_MAT_m": elevasi_mat,
        "Litologi": litologi,
        "Jenis_Akuifer": jenis_akuifer,
        "Ketebalan_Akuifer_m": ketebalan,
        "Konduktivitas_Hidraulik_m_hari": konduktivitas,
    })

    df.loc[[3, 17], "pH"] = np.nan
    df.loc[11, "TDS_mgL"] = np.nan
    df.loc[27, "Konduktivitas_Hidraulik_m_hari"] = np.nan
    df = pd.concat([df, df.iloc[[8]].copy()], ignore_index=True)
    return df


def buat_template_dataset():
    """
    Tujuan: membuat template CSV yang sesuai dengan kontrak kolom AquaSense.
    Input: tidak ada.
    Hasil: bytes CSV dan string teks yang dapat diunduh.
    Hubungan tahap: mendukung input pada Tahap 2.
    """
    df_template = pd.DataFrame(columns=daftar_kolom_wajib())
    return df_template.to_csv(index=False).encode("utf-8")


def nama_kolom_normal(nama):
    nama = unicodedata.normalize("NFKD", str(nama))
    return "".join(karakter for karakter in nama.lower() if karakter.isalnum())


def normalisasi_kolom_koordinat(df):
    df = df.copy()
    nama_normal = {nama_kolom_normal(kolom): kolom for kolom in df.columns}

    alias_koordinat = {
        "Latitude": (
            "lat", "latitude", "lintang", "latitudedegrees",
            "latdd", "latdec", "latdecimal", "latdeg",
        ),
        "Longitude": (
            "lon", "lng", "long", "longitude", "bujur", "longitudedegrees",
            "londd", "longdd", "londec", "longdec", "londecimal", "longdecimal",
            "londeg", "longdeg",
        ),
    }
    rename = {}
    for kolom_tujuan, alias_list in alias_koordinat.items():
        if kolom_tujuan in df.columns:
            continue
        sumber = next(
            (
                nama_normal[nama]
                for nama in nama_normal
                if nama in alias_list
                or (
                    kolom_tujuan == "Latitude"
                    and nama.startswith(("latitude", "lintang"))
                )
                or (
                    kolom_tujuan == "Longitude"
                    and nama.startswith(("longitude", "bujur"))
                )
            ),
            None,
        )
        if sumber is not None:
            rename[sumber] = kolom_tujuan

    df = df.rename(columns=rename)
    for kolom in ("Latitude", "Longitude"):
        if kolom not in df.columns:
            df[kolom] = np.nan
    return df


def baca_dataset_upload(file_upload):
    """
    Tujuan: membaca CSV atau Excel yang diunggah pengguna dengan penanganan error.
    Input: objek berkas Streamlit.
    Hasil: DataFrame hasil baca atau None apabila gagal.
    Hubungan tahap: sumber input pada Tahap 2, divalidasi Tahap 3.
    """
    try:
        nama = file_upload.name.lower()
        if nama.endswith(".csv"):
            df = pd.read_csv(file_upload)
        elif nama.endswith(".xlsx") or nama.endswith(".xls"):
            df = pd.read_excel(file_upload)
        else:
            st.error(t("Format tidak didukung. Gunakan file CSV atau Excel."))
            return None
        return normalisasi_kolom_koordinat(df)
    except Exception as exc:
        st.error(t(f"File tidak dapat dibaca: {exc}"))
        return None


def tampilkan_preview_dataset(df):
    """
    Tujuan: menampilkan ringkasan struktur dan missing value dataset.
    Input: DataFrame yang sedang dipilih.
    Hasil: tabel pratinjau dan metrik pengelolaan data.
    Hubungan tahap: pratinjau interaktif pada Tahap 2.
    """
    if df is None or df.empty:
        st.warning(t("Dataset belum tersedia atau tidak memiliki baris."))
        return
    c1, c2, c3, c4 = st.columns(4)
    c1.metric(t("Jumlah baris"), len(df))
    c2.metric(t("Jumlah kolom"), len(df.columns))
    c3.metric(t("Missing value"), int(df.isna().sum().sum()))
    c4.metric(t("Baris duplikat"), int(df.duplicated().sum()))
    st.dataframe(localized_dataframe(df), use_container_width=True)
    st.write(t("**Nama dan tipe kolom**"))
    st.dataframe(localized_dataframe(pd.DataFrame({
        "Kolom": df.columns,
        "Tipe Data": [str(df[col].dtype) for col in df.columns],
    })), use_container_width=True)


if "dataset_sintetik" not in st.session_state:
    st.session_state.dataset_sintetik = buat_dataset_sintetik()
if "df_mentah" not in st.session_state:
    st.session_state.df_mentah = st.session_state.dataset_sintetik.copy()

muat_css()


with st.sidebar:
    st.markdown(
        t("<div class='aquasense-sidebar-brand'>"
        f"{buat_logo_svg(40, 'sidebar')}"
        "<div class='aquasense-sidebar-brand-copy'>"
        "<div class='aquasense-sidebar-name'>AquaSense</div>"
        "<div class='aquasense-sidebar-tagline'>Groundwater Analytics</div>"
        "</div></div>"),
        unsafe_allow_html=True,
    )
    st.radio(
        t("Language / Bahasa"),
        options=("en", "id"),
        format_func=lambda language: {
            "en": "🇬🇧 English",
            "id": "🇮🇩 Bahasa Indonesia",
        }[language],
        horizontal=True,
        key="aquasense_language",
        label_visibility="visible",
    )
    st.header(t("Data & Navigasi"))
    menu_pages = [
        "🏠 Dashboard",
        "📁 Data Management",
        "🧹 Data Cleaning",
        "📊 Statistical Analysis",
        "🗺️ Spatial Visualization",
        "💧 Hydrogeological Interpretation",
        "📚 Reference Database",
    ]
    menu_key = "aquasense_navigation"
    if st.session_state.get(menu_key) == "🗂️ Data Management":
        st.session_state[menu_key] = "📁 Data Management"
    if st.session_state.get(menu_key) not in menu_pages:
        st.session_state[menu_key] = menu_pages[0]

    for index, menu in enumerate(menu_pages):
        st.button(
            t(menu),
            key=f"aquasense_nav_{index}",
            type="primary" if st.session_state[menu_key] == menu else "secondary",
            use_container_width=True,
            on_click=pilih_halaman,
            args=(menu,),
        )
    menu_aktif = st.session_state[menu_key]

if menu_aktif == "📁 Data Management":
    st.subheader(t("Data Management"))
    st.caption(t("Kelola sumber data dan filter yang digunakan oleh seluruh halaman."))
    sumber = st.radio(
        t("Sumber data"),
        ["Dataset Sintetis", "Upload Dataset"],
        horizontal=True,
        key="sumber_data",
        format_func=t,
    )

    if sumber == "Upload Dataset":
        file_upload = st.file_uploader(
            t("Unggah CSV atau Excel"),
            type=["csv", "xlsx", "xls"],
            key="dataset_upload",
        )
        if file_upload is not None:
            df_upload = baca_dataset_upload(file_upload)
            if df_upload is not None:
                st.session_state.df_mentah = df_upload
    elif st.session_state.get("previous_sumber_data") != "Dataset Sintetis":
        st.session_state.df_mentah = st.session_state.dataset_sintetik.copy()

    if st.button(t("Reset ke dataset sintetis")):
        st.session_state.df_mentah = st.session_state.dataset_sintetik.copy()
        st.session_state.previous_sumber_data = "Dataset Sintetis"
        st.rerun()

    st.download_button(
        t("Download Template Dataset (.csv)"),
        data=buat_template_dataset(),
        file_name="aquasense_template.csv",
        mime="text/csv",
    )
    st.session_state.previous_sumber_data = sumber


#===== TAHAP 3: CLEANING DATA & VALIDASI ERROR =====

# Tahap ini memvalidasi schema, mengonversi tipe numerik, menghapus duplikat,
# mengganti missing value secara aman, dan menandai nilai tidak masuk akal.


def cleaning_data(df_mentah):
    """
    Tujuan: menghasilkan dataset bersih dan ringkasan perubahan cleaning.
    Input: DataFrame mentah dari dataset sintetis atau upload.
    Hasil: tuple DataFrame bersih dan dictionary hasil validasi/cleaning.
    Hubungan tahap: memvalidasi input Tahap 2 dan menyiapkan data untuk Tahap 4-6.
    """
    df_mentah = normalisasi_kolom_koordinat(df_mentah)
    jumlah_awal = len(df_mentah)
    jumlah_duplikat = int(df_mentah.duplicated().sum())
    missing_awal = int(df_mentah.isna().sum().sum())

    status, pesan = validasi_dataframe(df_mentah)
    if not status:
        return None, {"error": pesan, "jumlah_awal": jumlah_awal,
                      "jumlah_duplikat": jumlah_duplikat, "missing_awal": missing_awal}

    numerik = [
        "Latitude", "Longitude", "Elevasi_m", "pH", "TDS_mgL", "EC_uScm",
        "Temperatur_C", "Kedalaman_MAT_m", "Elevasi_MAT_m",
        "Ketebalan_Akuifer_m", "Konduktivitas_Hidraulik_m_hari",
    ]
    for kolom in numerik:
        df_mentah[kolom] = pd.to_numeric(df_mentah[kolom], errors="coerce")

    df_mentah = df_mentah.drop_duplicates()

    invalid_mask = pd.Series(False, index=df_mentah.index)
    invalid_koordinat = (
        (df_mentah["Latitude"].notna()
         & ~df_mentah["Latitude"].between(-90, 90))
        | (df_mentah["Longitude"].notna()
           & ~df_mentah["Longitude"].between(-180, 180))
    )
    jumlah_invalid_koordinat = int(invalid_koordinat.sum())
    df_mentah.loc[invalid_koordinat, ["Latitude", "Longitude"]] = np.nan
    invalid_mask = pd.Series(False, index=df_mentah.index)
    invalid_mask |= df_mentah["pH"].notna() & ~df_mentah["pH"].between(0, 14)
    invalid_mask |= df_mentah["TDS_mgL"].notna() & (df_mentah["TDS_mgL"] < 0)
    invalid_mask |= df_mentah["EC_uScm"].notna() & (df_mentah["EC_uScm"] < 0)
    invalid_mask |= df_mentah["Temperatur_C"].notna() & ~df_mentah["Temperatur_C"].between(-5, 60)
    invalid_mask |= df_mentah["Kedalaman_MAT_m"].notna() & (df_mentah["Kedalaman_MAT_m"] < 0)
    invalid_mask |= df_mentah["Ketebalan_Akuifer_m"].notna() & (df_mentah["Ketebalan_Akuifer_m"] < 0)
    invalid_mask |= df_mentah["Konduktivitas_Hidraulik_m_hari"].notna() & (
        df_mentah["Konduktivitas_Hidraulik_m_hari"] < 0
    )
    jumlah_invalid = int(invalid_mask.sum()) + jumlah_invalid_koordinat
    df_mentah.loc[invalid_mask, numerik] = np.nan

    for kolom in numerik:
        if kolom in ("Latitude", "Longitude"):
            continue
        if df_mentah[kolom].isna().sum() and df_mentah[kolom].notna().any():
            df_mentah[kolom] = df_mentah[kolom].fillna(df_mentah[kolom].median())

    for kolom in ["ID_Sumur", "Litologi", "Jenis_Akuifer"]:
        if kolom in df_mentah.columns:
            df_mentah[kolom] = df_mentah[kolom].astype("string").str.strip()
            if df_mentah[kolom].isna().any() and df_mentah[kolom].dropna().size:
                df_mentah[kolom] = df_mentah[kolom].fillna(
                    df_mentah[kolom].mode().iloc[0]
                )

    if df_mentah["Elevasi_m"].notna().any() and df_mentah["Kedalaman_MAT_m"].notna().any():
        df_mentah["Elevasi_MAT_m"] = (
            df_mentah["Elevasi_m"] - df_mentah["Kedalaman_MAT_m"]
        )

    koordinat_hilang = df_mentah["Latitude"].isna() | df_mentah["Longitude"].isna()
    df_bersih = df_mentah.reset_index(drop=True)
    jumlah_data_ditangani = jumlah_duplikat + missing_awal + jumlah_invalid + int(koordinat_hilang.sum())

    laporan = {
        "jumlah_awal": jumlah_awal,
        "jumlah_duplikat": jumlah_duplikat,
        "missing_awal": missing_awal,
        "jumlah_invalid": jumlah_invalid,
        "jumlah_data_ditangani": jumlah_data_ditangani,
        "jumlah_akhir": len(df_bersih),
    }
    return df_bersih, laporan


df_mentah = st.session_state.df_mentah
df_bersih, laporan_cleaning = cleaning_data(df_mentah)


#===== TAHAP 4: ANALISIS STATISTIK =====

# Tahap ini menyajikan filter, statistik deskriptif,
# dan grafik perbandingan berdasarkan data yang difilter pengguna.


def hitung_statistik_deskriptif(df_filter):
    """
    Tujuan: menghitung mean, median, minimum, maksimum, dan standar deviasi.
    Input: DataFrame yang telah difilter.
    Hasil: DataFrame statistik parameter kualitas air dan akuifer.
    Hubungan tahap: digunakan pada tampilan Statistical Analysis (Tahap 4).
    """
    parameter = [
        "pH", "TDS_mgL", "EC_uScm", "Temperatur_C",
        "Kedalaman_MAT_m", "Elevasi_MAT_m", "Ketebalan_Akuifer_m",
        "Konduktivitas_Hidraulik_m_hari",
    ]
    parameter = [p for p in parameter if p in df_filter.columns]
    if df_filter.empty:
        return pd.DataFrame()
    return df_filter[parameter].agg(["mean", "median", "min", "max", "std"]).T.rename(
        columns={"mean": "Mean", "median": "Median", "min": "Minimum",
                 "max": "Maksimum", "std": "Standar Deviasi"}
    )


def buat_filter_analisis(df_bersih):
    """
    Tujuan: membangun filter litologi, jenis akuifer, dan ID sumur.
    Input: DataFrame bersih.
    Hasil: DataFrame yang mengikuti seluruh pilihan filter pengguna.
    Hubungan tahap: menghubungkan Tahap 2-6 melalui session state halaman.
    """
    litologi_options = sorted(df_bersih["Litologi"].dropna().unique().tolist())
    jenis_options = sorted(df_bersih["Jenis_Akuifer"].dropna().unique().tolist())
    id_options = sorted(df_bersih["ID_Sumur"].astype(str).unique().tolist())
    filter_options = {
        "filter_litologi_v2": litologi_options,
        "filter_jenis_akuifer_v2": jenis_options,
        "filter_id_sumur_v2": id_options,
    }
    signature_options = json.dumps(filter_options, sort_keys=True, default=str)
    if st.session_state.get("analysis_filter_options_signature") != signature_options:
        for key, options in filter_options.items():
            st.session_state[key] = options
        st.session_state["analysis_filter_options_signature"] = signature_options
    else:
        for key, options in filter_options.items():
            selected = st.session_state.get(key, options)
            if not isinstance(selected, (list, tuple, set)):
                selected = options
            st.session_state[key] = [
                option for option in options if option in selected
            ]

    def reset_analysis_filters():
        for key, options in filter_options.items():
            st.session_state[key] = options

    if menu_aktif == "📁 Data Management":
        st.markdown(t("#### Filter Analisis"))
        litologi = st.multiselect(
            t("Litologi"),
            litologi_options,
            key="filter_litologi_v2",
        )
        jenis = st.multiselect(
            t("Jenis akuifer"),
            jenis_options,
            key="filter_jenis_akuifer_v2",
        )
        id_sumur = st.multiselect(
            t("ID sumur"),
            id_options,
            key="filter_id_sumur_v2",
        )
        st.button(
            t("Reset filter"),
            on_click=reset_analysis_filters,
        )
    else:
        litologi = st.session_state["filter_litologi_v2"]
        jenis = st.session_state["filter_jenis_akuifer_v2"]
        id_sumur = st.session_state["filter_id_sumur_v2"]

    df_filter = df_bersih[
        df_bersih["Litologi"].isin(litologi)
        & df_bersih["Jenis_Akuifer"].isin(jenis)
        & df_bersih["ID_Sumur"].astype(str).isin(id_sumur)
    ].copy()
    return df_filter


if df_bersih is None:
    st.error(t("Dataset tidak dapat diproses. Periksa kelengkapan kolom wajib."))
    st.stop()

df_filter = buat_filter_analisis(df_bersih)

if menu_aktif == "📁 Data Management":
    st.markdown(t("#### Pratinjau Dataset"))
    tampilkan_preview_dataset(df_mentah)


def klasifikasi_tds(nilai):
    """
    Tujuan: mengklasifikasikan TDS berdasarkan acuan database sekunder.
    Input: nilai TDS dalam mg/L.
    Hasil: kelas tawar, mineralisasi sedang/payau, atau tinggi.
    Hubungan tahap: digunakan dalam interpretasi Tahap 6.
    """
    if pd.isna(nilai):
        return "Tidak tersedia"
    if nilai < 500:
        return "Air tawar"
    if nilai <= 1500:
        return "Mineralisasi sedang/payau"
    return "Mineralisasi tinggi"


def klasifikasi_ec(nilai):
    """
    Tujuan: mengklasifikasikan EC berdasarkan acuan database sekunder.
    Input: nilai EC dalam µS/cm.
    Hasil: kelas mineralisasi relatif rendah, sedang, atau tinggi.
    Hubungan tahap: digunakan dalam interpretasi Tahap 6.
    """
    if pd.isna(nilai):
        return "Tidak tersedia"
    if nilai < 750:
        return "Mineralisasi relatif rendah"
    if nilai <= 1500:
        return "Mineralisasi sedang"
    return "Mineralisasi tinggi"


#===== TAHAP 5: VISUALISASI SPASIAL & HIDROGEOLOGI =====

# Tahap ini membangun peta kartografis Matplotlib dengan UTM/DMS, kontur,
# IDW, karakteristik akuifer, grafik hidrogeologi, dan ekspor peta.


def konversi_koordinat(df_input, crs_sumber, sistem_grid, zona_utm):
    """
    Tujuan: mentransformasikan koordinat geografis atau menggunakan display DMS.
    Input: DataFrame, CRS sumber EPSG, pilihan grid, dan zona UTM.
    Hasil: array X/Y yang digunakan konsisten pada seluruh peta.
    Hubungan tahap: mengatur transformasi spasial pada Tahap 5.
    """
    lon = pd.to_numeric(df_input["Longitude"], errors="coerce").to_numpy()
    lat = pd.to_numeric(df_input["Latitude"], errors="coerce").to_numpy()
    if sistem_grid == "UTM":
        zona = zona_utm[:2]
        utara_selatan = zona_utm[-1].upper()
        epsg = (32600 if utara_selatan == "N" else 32700) + int(zona)
        transformer = pyproj.Transformer.from_crs(
            crs_sumber, f"EPSG:{epsg}", always_xy=True
        )
        x, y = transformer.transform(lon, lat)
        return np.asarray(x), np.asarray(y), f"EPSG:{epsg}"
    return lon, lat, "EPSG:4326 WGS84"


def format_dms(nilai, latitude=False):
    """
    Tujuan: mengonversi koordinat desimal menjadi derajat-menit-detik.
    Input: nilai lintang/bujur dan indikator jenis koordinat.
    Hasil: string DMS berarah LU/LS atau BT/BJ.
    Hubungan tahap: format label tepi peta pada Tahap 5.
    """
    arah = ""
    if latitude:
        arah = "LU" if nilai >= 0 else "LS"
    else:
        arah = "BT" if nilai >= 0 else "BB"
    nilai = abs(nilai)
    derajat = int(nilai)
    menit_desimal = (nilai - derajat) * 60
    menit = int(menit_desimal)
    detik = (menit_desimal - menit) * 60
    return f"{derajat}°{menit:02d}′{detik:.1f}″ {arah}"


def tambah_elemen_kartografi(ax, df, x, y, sistem_grid, crs_info, judul,
                             sumber_teks="Dataset aktif AquaSense",
                             tampil_label=False, tampilkan_titik=True):
    """
    Tujuan: menambahkan judul, grid, north arrow, scale bar, dan sumber peta.
    Input: axes, DataFrame, koordinat transformasi, dan pengaturan grid.
    Hasil: peta pada axes dengan elemen kartografi lengkap.
    Hubungan tahap: wrapper kartografi untuk semua peta Tahap 5.
    """
    ax.set_title(t(judul), fontsize=13, fontweight="bold", pad=12)
    ax.grid(True, linestyle=":", linewidth=0.7, alpha=0.65)
    ax.set_axisbelow(True)
    if sistem_grid == "UTM":
        ax.set_xlabel(t(f"Easting (m) — {crs_info}"))
        ax.set_ylabel(t(f"Northing (m) — {crs_info}"))
    else:
        ax.set_xlabel(t("Longitude"))
        ax.set_ylabel(t("Latitude"))

    if tampilkan_titik:
        ax.plot(x, y, "o", markerfacecolor="#0ea5e9", markeredgecolor="white",
                markersize=5, alpha=0.95, label=t("Sumur pengamatan"))
    if tampil_label:
        for id_sumur, xi, yi in zip(df["ID_Sumur"].astype(str), x, y):
            ax.annotate(id_sumur, (xi, yi), xytext=(3, 3),
                        textcoords="offset points", fontsize=7)

    ax.annotate(
        "N", xy=(0.96, 0.94), xytext=(0.96, 0.84),
        xycoords="axes fraction", ha="center", va="center",
        arrowprops=dict(arrowstyle="-|>", lw=1.5, color="black"),
        fontsize=10,
    )

    span_x = np.ptp(x) if len(x) > 1 else 1
    span_y = np.ptp(y) if len(y) > 1 else 1
    x_min, x_max = ax.get_xlim()
    y_min, y_max = ax.get_ylim()
    scale_value = max(span_x, span_y) * 0.20
    if sistem_grid == "UTM":
        scale_label = f"{scale_value / 1000:.1f} km"
        panjang_bar = scale_value
    else:
        lat_mean = float(np.mean(df["Latitude"]))
        meter_per_derajat = 111320
        scale_meter = max(span_x * meter_per_derajat * np.cos(np.deg2rad(lat_mean)), 100)
        scale_target = scale_meter * 0.20
        derajat_per_meter = 1 / (meter_per_derajat * np.cos(np.deg2rad(lat_mean)))
        panjang_bar = scale_target * derajat_per_meter
        scale_label = f"{scale_target / 1000:.2f} km"

    y_bar = y_min + (y_max - y_min) * 0.06
    x_bar = x_min + (x_max - x_min) * 0.06
    ax.plot([x_bar, x_bar + panjang_bar], [y_bar, y_bar],
            color="black", linewidth=4)
    ax.text(x_bar + panjang_bar / 2, y_bar + (y_max - y_min) * 0.015,
            scale_label, ha="center", va="bottom", fontsize=8)

    ax.text(
        0.01, -0.13,
        t(f"Sumber: {t(sumber_teks)} | Datum/grid: {crs_info}"),
        transform=ax.transAxes, fontsize=8, color="#334155",
    )
    ax.legend(loc="upper left", bbox_to_anchor=(0, 0.99), frameon=True)


def satuan_parameter(parameter):
    satuan = {
        "pH": "",
        "TDS_mgL": "mg/L",
        "EC_uScm": "µS/cm",
        "Temperatur_C": "°C",
        "Kedalaman_MAT_m": "m",
        "Elevasi_MAT_m": "m",
        "Elevasi_m": "m",
        "Ketebalan_Akuifer_m": "m",
        "Konduktivitas_Hidraulik_m_hari": "m/hari",
        "Transmisivitas_m2_hari": "m²/hari",
    }
    return satuan.get(parameter, "satuan tidak tersedia")


def interpolasi_idw(x, y, z, jumlah_grid=120, power=2.0):
    """
    IDW hanya mengestimasi nilai dalam convex hull titik valid; di luarnya No Data.
    Nilai pada koordinat duplikat dirata-ratakan hanya untuk proses interpolasi.
    """
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    z = np.asarray(z, dtype=float)
    valid = np.isfinite(x) & np.isfinite(y) & np.isfinite(z)
    points = np.column_stack((x[valid], y[valid]))
    values = z[valid]
    if len(values) < 3:
        return None, None, None, "Diperlukan minimal 3 titik dengan nilai valid."

    unique_points, inverse = np.unique(points, axis=0, return_inverse=True)
    sums = np.bincount(inverse, weights=values)
    counts = np.bincount(inverse)
    unique_values = sums / counts
    if len(unique_points) < 3:
        return None, None, None, "Diperlukan minimal 3 koordinat unik untuk interpolasi."

    try:
        triangulation = Delaunay(unique_points)
        hull = ConvexHull(unique_points)
    except QhullError:
        return None, None, None, "Sebaran titik kolinear atau tidak cukup untuk membentuk area."

    x_grid = np.linspace(unique_points[:, 0].min(), unique_points[:, 0].max(), jumlah_grid)
    y_grid = np.linspace(unique_points[:, 1].min(), unique_points[:, 1].max(), jumlah_grid)
    xx, yy = np.meshgrid(x_grid, y_grid)
    grid_points = np.column_stack((xx.ravel(), yy.ravel()))
    estimates = np.empty(len(grid_points), dtype=float)
    for start in range(0, len(grid_points), 256):
        stop = min(start + 256, len(grid_points))
        batch_points = grid_points[start:stop]
        distances = np.linalg.norm(
            batch_points[:, None, :] - unique_points[None, :, :], axis=2
        )
        nearest = np.argmin(distances, axis=1)
        exact = distances[np.arange(len(distances)), nearest] <= 1e-12
        safe_distances = np.maximum(distances, 1e-12)
        weights = 1.0 / np.power(safe_distances, power)
        batch_estimates = (
            np.sum(weights * unique_values[None, :], axis=1)
            / np.sum(weights, axis=1)
        )
        batch_estimates[exact] = unique_values[nearest[exact]]
        estimates[start:stop] = batch_estimates

    inside_hull = triangulation.find_simplex(grid_points) >= 0
    estimates[~inside_hull] = np.nan
    zz = estimates.reshape(xx.shape)
    if np.isfinite(zz).sum() < 4:
        return None, None, None, "Grid interpolasi terlalu jarang berada di dalam convex hull."
    hull_points = unique_points[hull.vertices]
    hull_x = np.append(hull_points[:, 0], hull_points[0, 0])
    hull_y = np.append(hull_points[:, 1], hull_points[0, 1])
    return xx, yy, zz, (hull_x, hull_y)


def buat_peta_interpolasi(df, parameter, sistem_grid, x, y, crs_info,
                          colormap, resolusi, label_id, judul=None):
    """Render permukaan IDW numerik yang dimask ke convex hull titik pengamatan."""
    fig, ax = plt.subplots(figsize=(9, 7))
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    z = pd.to_numeric(df[parameter], errors="coerce").to_numpy(dtype=float)
    valid = np.isfinite(x) & np.isfinite(y) & np.isfinite(z)
    x_valid, y_valid, z_valid = x[valid], y[valid], z[valid]
    unit = satuan_parameter(parameter)
    label = f"{parameter} ({unit})" if unit else parameter
    xx, yy, zz, hull_xy = interpolasi_idw(
        x_valid, y_valid, z_valid, jumlah_grid=resolusi
    )
    status_warning = None

    if xx is None:
        status_warning = hull_xy or "Interpolasi tidak dapat dibentuk dari data ini."
        points = ax.scatter(
            x_valid, y_valid, c=z_valid, cmap=colormap, s=34,
            edgecolor="black", linewidth=0.45, alpha=0.85,
            label=t("Titik pengamatan"),
        )
        fig.colorbar(points, ax=ax, label=t(label))
    else:
        z_min, z_max = float(np.min(z_valid)), float(np.max(z_valid))
        plot_min, plot_max = z_min, z_max
        if plot_min == plot_max:
            padding = max(abs(plot_min) * 1e-6, 1e-6)
            plot_min, plot_max = plot_min - padding, plot_max + padding
        levels = np.linspace(plot_min, plot_max, 17)
        surface = ax.contourf(
            xx, yy, np.ma.masked_invalid(zz), levels=levels,
            cmap=colormap, norm=Normalize(vmin=plot_min, vmax=plot_max),
            extend="neither",
        )
        fig.colorbar(surface, ax=ax, label=t(label))
        hull_x, hull_y = hull_xy
        ax.plot(hull_x, hull_y, color="#334155", linewidth=1.0,
                linestyle="--", label=t("Batas convex hull"))
        ax.scatter(
            x_valid, y_valid, c=z_valid, cmap=colormap,
            norm=Normalize(vmin=plot_min, vmax=plot_max), s=30,
            edgecolor="white", linewidth=0.7, alpha=0.9,
            label=t("Titik pengamatan"),
        )
    ax.set_aspect("equal", adjustable="datalim")
    tambah_elemen_kartografi(
        ax, df, x, y, sistem_grid, crs_info,
        judul or f"Peta Interpolasi {parameter}",
        tampil_label=label_id, tampilkan_titik=False,
    )
    ax.text(0.01, 0.01, t(status_warning or (
        f"IDW pangkat 2; rentang nilai pengamatan "
        f"{float(np.min(z_valid)):g}–{float(np.max(z_valid)):g} {unit}. "
        "Area di luar convex hull ditampilkan sebagai No Data."
    )), transform=ax.transAxes, fontsize=8,
            bbox=dict(facecolor="white", alpha=0.88))
    fig.tight_layout()
    return fig, status_warning


def buat_peta_kontur(df, sistem_grid, x, y, crs_info, interval, resolusi=120):
    """Interpolasi elevasi MAT menggunakan IDW lalu menggambar permukaan dan kontur."""
    fig, ax = plt.subplots(figsize=(9, 7))
    z = pd.to_numeric(df["Elevasi_MAT_m"], errors="coerce").to_numpy(dtype=float)
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    valid = np.isfinite(x) & np.isfinite(y) & np.isfinite(z)
    x_valid, y_valid, z_valid = x[valid], y[valid], z[valid]
    xx, yy, zz, hull_xy = interpolasi_idw(
        x_valid, y_valid, z_valid, jumlah_grid=resolusi
    )
    status_warning = None
    if xx is None:
        status_warning = hull_xy or "Interpolasi elevasi MAT tidak dapat dibentuk."
        points = ax.scatter(
            x_valid, y_valid, c=z_valid, cmap="YlGnBu", s=34,
            edgecolor="black", linewidth=0.45, label=t("Titik pengamatan"),
        )
        fig.colorbar(points, ax=ax, label=t("Elevasi MAT (m)"))
    else:
        z_min, z_max = float(np.min(z_valid)), float(np.max(z_valid))
        plot_min, plot_max = z_min, z_max
        if plot_min == plot_max:
            padding = max(abs(plot_min) * 1e-6, 1e-6)
            plot_min, plot_max = plot_min - padding, plot_max + padding
        levels = np.linspace(plot_min, plot_max, max(2, int(interval) + 1))
        surface = ax.contourf(
            xx, yy, np.ma.masked_invalid(zz), levels=levels,
            cmap="YlGnBu", norm=Normalize(vmin=plot_min, vmax=plot_max),
        )
        contours = ax.contour(
            xx, yy, np.ma.masked_invalid(zz), levels=levels,
            colors="#164e63", linewidths=0.65,
        )
        ax.clabel(contours, inline=True, fontsize=7, fmt="%.1f")
        fig.colorbar(surface, ax=ax, label=t("Elevasi MAT (m)"))
        hull_x, hull_y = hull_xy
        ax.plot(hull_x, hull_y, color="#334155", linewidth=1.0,
                linestyle="--", label=t("Batas convex hull"))
        ax.scatter(
            x_valid, y_valid, c=z_valid, cmap="YlGnBu",
            norm=Normalize(vmin=plot_min, vmax=plot_max), s=30,
            edgecolor="white", linewidth=0.7, alpha=0.9,
            label=t("Titik pengamatan"),
        )
        info = t(
            f"IDW pangkat 2; rentang elevasi MAT {z_min:g}–{z_max:g} m. "
            "Area di luar convex hull ditampilkan sebagai No Data."
        )
    if xx is None:
        info = status_warning

    ax.set_aspect("equal", adjustable="datalim")
    tambah_elemen_kartografi(
        ax, df, x, y, sistem_grid, crs_info,
        "Peta Interpolasi dan Kontur Elevasi Muka Air Tanah",
        tampilkan_titik=False,
    )
    ax.text(0.01, 0.01, t(info), transform=ax.transAxes, fontsize=8,
            bbox=dict(facecolor="white", alpha=0.88))
    fig.tight_layout()
    return fig, status_warning


def warna_kategori_spasial(df):
    """Create one deterministic palette shared by lithology and aquifer categories."""
    kategori = set()
    for kolom in ("Litologi", "Jenis_Akuifer"):
        if kolom in df.columns:
            nilai = df[kolom].dropna().astype(str).str.strip()
            kategori.update(nilai[nilai.ne("")].tolist())
    kategori = sorted(kategori)
    warna = []
    for nama_palette in ("tab20", "tab20b", "tab20c"):
        warna.extend(plt.get_cmap(nama_palette).colors)
    if len(kategori) > len(warna):
        palette_lanjutan = plt.get_cmap("turbo")
        warna.extend(
            palette_lanjutan(nilai)
            for nilai in np.linspace(0, 1, len(kategori) - len(warna))
        )
    return dict(zip(kategori, warna))


def buat_peta_kategorikal_nearest_neighbor(
    df, parameter, sistem_grid, x, y, crs_info, zona_utm,
    resolusi, ukuran, label_id, warna_map,
):
    """Map categorical values by projected nearest-neighbor within a convex hull."""
    fig, ax = plt.subplots(figsize=(9, 7))
    x_display = np.asarray(x, dtype=float)
    y_display = np.asarray(y, dtype=float)
    if sistem_grid == "UTM":
        x_distance, y_distance = x_display, y_display
        transformer_tampilan = None
        crs_jarak = crs_info
    else:
        zona = int(zona_utm[:2])
        hemisfer = zona_utm[-1].upper()
        epsg_utm = (32600 if hemisfer == "N" else 32700) + zona
        transformer_proyeksi = pyproj.Transformer.from_crs(
            "EPSG:4326", f"EPSG:{epsg_utm}", always_xy=True
        )
        x_distance, y_distance = transformer_proyeksi.transform(
            x_display, y_display
        )
        transformer_tampilan = pyproj.Transformer.from_crs(
            f"EPSG:{epsg_utm}", "EPSG:4326", always_xy=True
        )
        crs_jarak = f"EPSG:{epsg_utm}"

    labels = df[parameter].astype("string").str.strip()
    category_valid = (labels.notna() & labels.ne("")).to_numpy(
        dtype=bool, na_value=False
    )
    valid = (
        np.isfinite(x_distance)
        & np.isfinite(y_distance)
        & category_valid
    )
    rows = pd.DataFrame({
        "distance_x": np.asarray(x_distance)[valid],
        "distance_y": np.asarray(y_distance)[valid],
        "display_x": x_display[valid],
        "display_y": y_display[valid],
        "category": labels[valid].astype(str).to_numpy(),
        "source_index": df.index.to_numpy()[valid],
    })
    warning_parts = []
    omitted = len(df) - len(rows)
    if omitted:
        warning_parts.append(
            f"{omitted} baris dengan koordinat/kategori kosong atau tidak valid diabaikan."
        )

    if rows.empty:
        ax.set_title(t(f"Peta Persebaran {parameter} - Nearest Neighbor"))
        ax.set_xlabel(t("Easting (m)" if sistem_grid == "UTM" else "Longitude"))
        ax.set_ylabel(t("Northing (m)" if sistem_grid == "UTM" else "Latitude"))
        ax.grid(True, linestyle=":", linewidth=0.7, alpha=0.65)
        warning_parts.append("Tidak ada titik dengan koordinat dan kategori valid.")
        ax.text(
            0.5, 0.5, t(warning_parts[-1]), transform=ax.transAxes,
            ha="center", va="center",
        )
        fig.tight_layout()
        return fig, " ".join(warning_parts)

    rows["category_count"] = rows.groupby(
        ["distance_x", "distance_y"]
    )["category"].transform("nunique")
    conflict_rows = rows.loc[rows["category_count"] > 1]
    conflict_points = conflict_rows.drop_duplicates(
        subset=["distance_x", "distance_y"]
    )
    training = rows.loc[rows["category_count"] == 1].drop_duplicates(
        subset=["distance_x", "distance_y"]
    ).copy()
    if not conflict_points.empty:
        warning_parts.append(
            f"{len(conflict_points)} koordinat memiliki kategori berbeda; "
            "seluruh titik konflik dikeluarkan dari interpolasi dan ditandai X."
        )

    # Keep every observed category visible in the legend, including conflict-only categories.
    training_categories = set(training["category"].unique())
    for category in sorted(rows["category"].unique()):
        if category not in training_categories:
            ax.scatter(
                [], [], s=max(24, min(int(ukuran), 55)),
                color=warna_map[category], edgecolor="white",
                linewidth=0.65, label=f"{category} (konflik saja; dikecualikan)",
            )
            continue
        subset = rows.loc[
            (rows["category"] == category) & (rows["category_count"] == 1)
        ]
        ax.scatter(
            subset["display_x"], subset["display_y"],
            s=max(24, min(int(ukuran), 55)),
            color=warna_map[category], edgecolor="white",
            linewidth=0.65, alpha=0.95, label=category, zorder=4,
        )
    if not conflict_points.empty:
        conflict_display_x = conflict_points["display_x"].to_numpy()
        conflict_display_y = conflict_points["display_y"].to_numpy()
        if sistem_grid == "DMS":
            conflict_display_x, conflict_display_y = transformer_tampilan.transform(
                conflict_points["distance_x"].to_numpy(),
                conflict_points["distance_y"].to_numpy(),
            )
        ax.scatter(
            conflict_display_x, conflict_display_y,
            marker="x", s=65, color="#111827", linewidth=1.5,
            label=t("Koordinat konflik (dikecualikan)"), zorder=5,
        )

    training_points = training[["distance_x", "distance_y"]].to_numpy(dtype=float)
    categories = sorted(training["category"].unique())
    training["category_code"] = training["category"].map(
        {category: index for index, category in enumerate(categories)}
    )
    area_ready = len(training) >= 3
    if area_ready:
        try:
            triangulation = Delaunay(training_points)
            hull = ConvexHull(training_points)
        except QhullError:
            area_ready = False
            warning_parts.append(
                "Sebaran titik kategori tidak membentuk area; hanya titik pengamatan ditampilkan."
            )
    else:
        warning_parts.append(
            "Diperlukan minimal 3 koordinat unik berkategori untuk memetakan area."
        )

    if area_ready:
        x_grid = np.linspace(training_points[:, 0].min(), training_points[:, 0].max(), resolusi)
        y_grid = np.linspace(training_points[:, 1].min(), training_points[:, 1].max(), resolusi)
        xx, yy = np.meshgrid(x_grid, y_grid)
        grid_points = np.column_stack((xx.ravel(), yy.ravel()))
        tree = cKDTree(training_points)
        nearest_distances, nearest_indices = tree.query(grid_points, k=2)
        training_codes = training["category_code"].to_numpy(dtype=int)
        grid_codes = training_codes[nearest_indices[:, 0]].copy()
        tied = np.isclose(
            nearest_distances[:, 0], nearest_distances[:, 1],
            rtol=1e-12, atol=1e-9,
        )
        for grid_index in np.flatnonzero(tied):
            tolerance = max(1e-9, nearest_distances[grid_index, 0] * 1e-12)
            candidates = tree.query_ball_point(
                grid_points[grid_index], nearest_distances[grid_index, 0] + tolerance
            )
            if candidates:
                grid_codes[grid_index] = int(
                    np.min(training_codes[np.asarray(candidates, dtype=int)])
                )
        inside_hull = triangulation.find_simplex(grid_points) >= 0
        category_grid = np.full(len(grid_points), np.nan, dtype=float)
        category_grid[inside_hull] = grid_codes[inside_hull]
        category_grid = category_grid.reshape(xx.shape)
        if np.isfinite(category_grid).sum() < 4:
            warning_parts.append(
                "Resolusi grid terlalu rendah untuk mengisi area convex hull."
            )
        else:
            if transformer_tampilan is not None:
                xx, yy = transformer_tampilan.transform(xx, yy)
            hull_points = training_points[hull.vertices]
            hull_x = np.append(hull_points[:, 0], hull_points[0, 0])
            hull_y = np.append(hull_points[:, 1], hull_points[0, 1])
            if transformer_tampilan is not None:
                hull_x, hull_y = transformer_tampilan.transform(hull_x, hull_y)
            category_cmap = ListedColormap([warna_map[category] for category in categories])
            category_norm = BoundaryNorm(
                np.arange(len(categories) + 1) - 0.5, category_cmap.N
            )
            permukaan = ax.pcolormesh(
                xx, yy, np.ma.masked_invalid(category_grid),
                cmap=category_cmap, norm=category_norm,
                shading="auto", alpha=0.68, zorder=1,
            )
            clip_boundary = MplPolygon(
                np.column_stack((hull_x, hull_y)),
                closed=True,
                transform=ax.transData,
            )
            permukaan.set_clip_path(clip_boundary)
            ax.plot(
                hull_x, hull_y, color="#111827", linestyle="--",
                linewidth=1.1, label=t("Batas area (convex hull)"), zorder=3,
            )

    df_map = df.loc[rows["source_index"]].copy()
    map_x = rows["display_x"].to_numpy(dtype=float)
    map_y = rows["display_y"].to_numpy(dtype=float)
    ax.set_aspect("equal", adjustable="datalim")
    tambah_elemen_kartografi(
        ax, df_map, map_x, map_y, sistem_grid,
        "EPSG:4326 WGS84" if sistem_grid == "DMS" else crs_info,
        t(f"Peta Persebaran {parameter} - Nearest Neighbor"),
        sumber_teks=(
            "Kategori dataset aktif; Nearest Neighbor pada " + crs_jarak
        ),
        tampil_label=label_id, tampilkan_titik=False,
    )
    ax.text(
        0.01, 0.01,
        t(
            "Nearest Neighbor kategorikal; area di luar convex hull adalah No Data. "
            "Batas hasil estimasi, bukan batas geologi/akuifer terverifikasi."
        ),
        transform=ax.transAxes, fontsize=8,
        bbox=dict(facecolor="white", alpha=0.88),
    )
    fig.tight_layout()
    return fig, " ".join(warning_parts) if warning_parts else None


def buat_grafik_hidrogeologi(df, jenis_grafik):
    """
    Tujuan: membuat grafik hubungan hidrogeologi yang dipilih pengguna.
    Input: DataFrame terfilter dan jenis grafik.
    Hasil: figure Matplotlib dengan judul, sumbu, satuan, dan legenda.
    Hubungan tahap: Visualisasi 5 pada Tahap 5.
    """
    fig, ax = plt.subplots(figsize=(8, 5))
    if jenis_grafik == "Kedalaman MAT terhadap TDS":
        ax.scatter(df["Kedalaman_MAT_m"], df["TDS_mgL"], color="#0284c7")
        ax.set_xlabel(t("Kedalaman MAT (m)"))
        ax.set_ylabel(t("TDS (mg/L)"))
    elif jenis_grafik == "TDS terhadap EC":
        ax.scatter(df["TDS_mgL"], df["EC_uScm"], color="#16a34a")
        ax.set_xlabel(t("TDS (mg/L)"))
        ax.set_ylabel(t("EC (µS/cm)"))
    elif jenis_grafik == "Ketebalan terhadap Konduktivitas":
        ax.scatter(df["Ketebalan_Akuifer_m"],
                   df["Konduktivitas_Hidraulik_m_hari"], color="#7c3aed")
        ax.set_xlabel(t("Ketebalan Akuifer (m)"))
        ax.set_ylabel(t("Konduktivitas Hidraulik (m/hari)"))
    else:
        df.groupby("Litologi", observed=True)["pH"].mean().sort_values().plot(
            kind="bar", ax=ax, color="#0891b2"
        )
        ax.set_xlabel(t("Litologi"))
        ax.set_ylabel(t("pH"))
    ax.set_title(t(jenis_grafik))
    ax.grid(True, linestyle=":", alpha=0.6)
    fig.tight_layout()
    return fig


#===== TAHAP 6: KARAKTERISASI AKUIFER, INTERPRETASI & EKSPOR =====

# Tahap ini menghasilkan narasi interpretasi, karakterisasi akuifer,
# laporan ekspor teks/CSV, serta unduhan peta dalam PNG/JPG/PDF.


def buat_interpretasi_hidrogeologi(df_bersih, DATABASE_SEKUNDER):
    """
    Tujuan: menghasilkan narasi interpretasi hidrogeologi dari data aktif.
    Input: DataFrame bersih atau terfilter dan basis referensi sekunder.
    Hasil: string interpretasi yang mencakup kualitas, geologi, akuifer, dan rekomendasi.
    Hubungan tahap: inti interpretasi otomatis pada Tahap 6.
    """
    if df_bersih is None or df_bersih.empty:
        return t(
            "Data tidak cukup untuk interpretasi. Silakan sesuaikan filter atau unggah dataset."
        )

    rerata_ph = df_bersih["pH"].mean()
    rerata_tds = df_bersih["TDS_mgL"].mean()
    rerata_ec = df_bersih["EC_uScm"].mean()
    kelas_tds = klasifikasi_tds(rerata_tds)
    kelas_ec = klasifikasi_ec(rerata_ec)
    litologi_dominan = df_bersih["Litologi"].mode().iloc[0] if df_bersih["Litologi"].notna().any() else "Tidak tersedia"
    akuifer_dominan = df_bersih["Jenis_Akuifer"].mode().iloc[0] if df_bersih["Jenis_Akuifer"].notna().any() else "Tidak tersedia"

    acuan_ph = "sejalan" if 6.5 <= rerata_ph <= 8.5 else "di luar"
    rata_kedalaman = df_bersih["Kedalaman_MAT_m"].mean()
    rata_elevasi_mat = df_bersih["Elevasi_MAT_m"].mean()
    rata_tebal = df_bersih["Ketebalan_Akuifer_m"].mean()
    rata_k = df_bersih["Konduktivitas_Hidraulik_m_hari"].mean()

    litologi_tds = df_bersih.groupby("Litologi", observed=True)["TDS_mgL"].mean().sort_values(ascending=False)
    litologi_tertinggi = litologi_tds.index[0] if len(litologi_tds) else "Tidak tersedia"

    if resolve_language(st.session_state.get("aquasense_language", "en")) == "en":
        kelas_tds_en = {
            "Air tawar": "freshwater",
            "Mineralisasi sedang/payau": "moderate mineralization/brackish",
            "Mineralisasi tinggi": "high mineralization",
        }.get(kelas_tds, kelas_tds)
        kelas_ec_en = {
            "Mineralisasi relatif rendah": "relatively low mineralization",
            "Mineralisasi sedang": "moderate mineralization",
            "Mineralisasi tinggi": "high mineralization",
        }.get(kelas_ec, kelas_ec)
        acuan_ph_en = "within" if acuan_ph == "sejalan" else "outside"
        konteks_litologi = t(
            DATABASE_SEKUNDER.get(
                litologi_dominan,
                "Karakteristik litologi tidak tersedia dalam basis data sekunder.",
            )
        )
        return (
            f"**A. General groundwater quality.** Across {len(df_bersih)} active wells, "
            f"mean pH is {rerata_ph:.2f}, TDS is {rerata_tds:.1f} mg/L, and EC is "
            f"{rerata_ec:.1f} µS/cm. Based on the secondary-data references, average "
            f"conditions indicate {kelas_tds_en} TDS and {kelas_ec_en} EC. Mean pH is "
            f"{acuan_ph_en} the reference range of 6.5–8.5. This is a hydrogeological "
            "screening, not a comprehensive drinking-water safety assessment.\n\n"
            f"**B. Geological context.** The dominant lithology is {litologi_dominan}. "
            f"{konteks_litologi} The lithology with the highest mean TDS in the active "
            f"data is {litologi_tertinggi}. This pattern may relate to water-rock "
            "interaction, contact time, mineral dissolution, fractures, or local "
            "geological composition. It is indicative and requires geochemical and "
            "field-geological evidence for confirmation.\n\n"
            f"**C. Aquifer characteristics.** The dominant aquifer type is "
            f"{akuifer_dominan}. Mean groundwater depth is {rata_kedalaman:.2f} m and "
            f"mean groundwater head elevation is {rata_elevasi_mat:.2f} m. Mean aquifer "
            f"thickness is {rata_tebal:.2f} m, while mean hydraulic conductivity is "
            f"{rata_k:.3f} m/day. K indicates potential horizontal flow, but productivity "
            "is not determined by conductivity or thickness alone; porosity, "
            "transmissivity, fractures, aquifer boundaries, effective stress, and other "
            "geological conditions also matter.\n\n"
            "**D. Hydrogeochemical relationships.** TDS and EC variations between wells "
            "should be considered alongside lithology and aquifer type. Higher TDS/EC "
            "within a lithology may reflect mineral dissolution, while differences in "
            "aquifer depth or pressure may produce different water-rock contact times. "
            "Correlation is not evidence of causation.\n\n"
            f"**E. Hydrogeological summary.** Active groundwater has mean TDS classified "
            f"as {kelas_tds_en}, mean EC classified as {kelas_ec_en}, and mean pH of "
            f"{rerata_ph:.2f}. The aquifer is predominantly {akuifer_dominan.lower()} in "
            f"{litologi_dominan.lower()} lithology. Flow potential should be confirmed "
            "with pumping tests and transmissivity measurements. Further work should "
            "include major-ion analysis, isotopes, periodic groundwater-level monitoring, "
            "aquifer-boundary information, and field geological mapping before drawing "
            "productivity conclusions."
        )

    narasi = (
        f"**A. Kondisi umum kualitas air tanah.** Dari {len(df_bersih)} sumur aktif, "
        f"rata-rata pH adalah {rerata_ph:.2f}, TDS {rerata_tds:.1f} mg/L, dan EC "
        f"{rerata_ec:.1f} µS/cm. Berdasarkan acuan data sekunder, kondisi rata-rata "
        f"menunjukkan {kelas_tds.lower()} untuk TDS dan {kelas_ec.lower()} untuk EC. "
        f"Rata-rata pH {acuan_ph} rentang acuan 6,5–8,5. Analisis ini bersifat hidrogeologis "
        f"dan bukan penilaian kelayakan air minum menyeluruh.\n\n"

        f"**B. Hubungan dengan kondisi geologi.** Litologi dominan adalah {litologi_dominan}. "
        f"{DATABASE_SEKUNDER.get(litologi_dominan, 'Karakteristik litologi tidak tersedia dalam basis data sekunder.')} "
        f"Litologi dengan rata-rata TDS tertinggi dalam data aktif adalah {litologi_tertinggi}; "
        f"pola ini dapat berkaitan dengan interaksi air-batuan, durasi kontak, pelarutan mineral, "
        f"rekahan, atau pengaruh komposisi geologi setempat. Hubungan tersebut bersifat indikatif "
        f"dan memerlukan data geokimia serta geologi lapangan untuk ditetapkan.\n\n"

        f"**C. Karakteristik akuifer.** Jenis akuifer dominan adalah {akuifer_dominan}. "
        f"Rata-rata kedalaman MAT adalah {rata_kedalaman:.2f} m dan rata-rata elevasi MAT "
        f"{rata_elevasi_mat:.2f} m. Ketebalan akuifer rata-rata mencapai {rata_tebal:.2f} m, "
        f"sedangkan konduktivitas hidraulik rata-rata sekitar {rata_k:.3f} m/hari. Nilai K tersebut "
        f"memberi indikasi potensi aliran horizontal, namun produktivitas tidak ditentukan oleh "
        f"konduktivitas atau ketebalan saja; porositas, transmisivitas, rekahan, batas akuifer, "
        f"tegangan efektif, dan kondisi geologi lainnya juga berperan.\n\n"

        f"**D. Hubungan hidrogeokimia dan akuifer.** Variasi TDS dan EC antarsumur perlu dilihat "
        f"bersama litologi dan jenis akuifer. TDS/EC yang lebih tinggi pada satu litologi dapat "
        f"mencerminkan proses pelarutan mineral, sedangkan beda kedalaman atau tekanan akuifer "
        f"dapat menghasilkan waktu kontak air-batuan yang berbeda. Korelasi antardata tidak "
        f"dipakai untuk menyimpulkan hubungan sebab-akibat.\n\n"

        f"**E. Kesimpulan hidrogeologi.** Kondisi air tanah aktif menunjukkan TDS rata-rata "
        f"{kelas_tds.lower()}, EC rata-rata {kelas_ec.lower()}, dan pH {rerata_ph:.2f}. "
        f"Akuifer didominasi oleh {akuifer_dominan.lower()} pada litologi {litologi_dominan.lower()} "
        f"dengan potensi aliran yang perlu dikonfirmasi oleh uji pemompaan dan pengukuran transmisivitas. "
        f"Disarankan menambah pengujian anion-kation utama, isotop, pengukuran MAT berkala, "
        f"informasi batas akuifer, serta peta geologi lapangan sebelum mengambil kesimpulan produktivitas."
    )
    return narasi


def unduh_figure(fig, format_gambar):
    """
    Tujuan: menyimpan figure ke buffer sesuai format PNG/SVG/PDF/JPG.
    Input: objek figure Matplotlib dan nama format.
    Hasil: bytes file siap diunduh dan nama tipe MIME.
    Hubungan tahap: ekspor peta pada Tahap 5-6.
    """
    buffer = io.BytesIO()
    format_normal = format_gambar.lower()
    if format_normal == "jpg":
        fig.savefig(buffer, format="jpeg", dpi=300, bbox_inches="tight")
        mime = "image/jpeg"
    elif format_normal == "pdf":
        fig.savefig(buffer, format="pdf", bbox_inches="tight")
        mime = "application/pdf"
    elif format_normal == "svg":
        fig.savefig(buffer, format="svg", bbox_inches="tight")
        mime = "image/svg+xml"
    else:
        fig.savefig(buffer, format="png", dpi=300, bbox_inches="tight")
        mime = "image/png"
    buffer.seek(0)
    return buffer.getvalue(), mime


def nama_file_aman(nama):
    nama = re.sub(r"[^\w\-]+", "_", str(nama).strip(), flags=re.UNICODE)
    nama = re.sub(r"_+", "_", nama).strip("_")
    return nama.lower() or "aquasense_visualisasi"


def tampilkan_tombol_download_figure(fig, nama_dasar, key_dasar, formats=None):
    if formats is None:
        formats = ["PNG", "SVG", "PDF"]
    kolom = st.columns(len(formats))
    nama_dasar = nama_file_aman(nama_dasar)
    for kolom_download, format_gambar in zip(kolom, formats):
        data_gambar, mime = unduh_figure(fig, format_gambar)
        ekstensi = format_gambar.lower()
        with kolom_download:
            st.download_button(
                t(f"Download {format_gambar}"),
                data=data_gambar,
                file_name=f"{nama_dasar}.{ekstensi}",
                mime=mime,
                key=f"{key_dasar}_{ekstensi}",
                use_container_width=True,
            )


def buat_laporan_statistik(df_filter):
    """
    Tujuan: menyusun laporan statistik dalam bentuk teks.
    Input: DataFrame terfilter.
    Hasil: string laporan statistik.
    Hubungan tahap: digunakan pada tombol ekspor Tahap 6.
    """
    statistik = hitung_statistik_deskriptif(df_filter)
    lines = [
        t("AquaSense - Laporan Statistik"),
        "=" * 32,
        f"{t('Jumlah sumur')}: {len(df_filter)}",
        "",
    ]
    if not statistik.empty:
        lines.append(localized_dataframe(statistik).round(4).to_string())
    return "\n".join(lines)


if menu_aktif == "🏠 Dashboard":
    render_dashboard_landing()


elif menu_aktif == "🧹 Data Cleaning":
    st.subheader(t("Data Cleaning & Validation"))
    if "error" in laporan_cleaning:
        for pesan in laporan_cleaning["error"]:
            st.error(t(pesan))
    else:
        c1, c2, c3, c4, c5, c6 = st.columns(6)
        c1.metric(t("Data awal"), laporan_cleaning["jumlah_awal"])
        c2.metric(t("Duplikat"), laporan_cleaning["jumlah_duplikat"])
        c3.metric(t("Missing awal"), laporan_cleaning["missing_awal"])
        c4.metric(t("Data tidak valid"), laporan_cleaning["jumlah_invalid"])
        c5.metric(t("Data ditangani"), laporan_cleaning["jumlah_data_ditangani"])
        c6.metric(t("Data akhir"), laporan_cleaning["jumlah_akhir"])
        st.success(
            t("Duplikat dihapus, missing numerik diisi median, missing kategorikal diisi modus. "
            "Koordinat dan parameter penting di luar rentang ditandai dan koordinat tidak valid dibuang.")
        )
        st.markdown(t("#### Dataset mentah"))
        st.dataframe(localized_dataframe(df_mentah), use_container_width=True)
        st.markdown(t("#### Dataset bersih"))
        st.dataframe(localized_dataframe(df_bersih), use_container_width=True)


elif menu_aktif == "📊 Statistical Analysis":
    st.subheader(t("Statistical Analysis"))
    if df_filter.empty:
        st.warning(t("Tidak ada hasil untuk filter saat ini."))
    else:
        st.markdown(t("#### Statistik deskriptif"))
        st.dataframe(localized_dataframe(hitung_statistik_deskriptif(df_filter).round(4)),
                     use_container_width=True)

        pasangan = [
            ("TDS_mgL", "EC_uScm"),
            ("pH", "TDS_mgL"),
            ("Kedalaman_MAT_m", "TDS_mgL"),
            ("Ketebalan_Akuifer_m", "Konduktivitas_Hidraulik_m_hari"),
        ]
        parameter_numerik = [
            "pH", "TDS_mgL", "EC_uScm", "Temperatur_C",
            "Kedalaman_MAT_m", "Elevasi_MAT_m", "Ketebalan_Akuifer_m",
            "Konduktivitas_Hidraulik_m_hari",
        ]
        c1, c2 = st.columns(2)
        x_var = c1.selectbox(t("Variabel X"), parameter_numerik,
                             index=parameter_numerik.index(pasangan[0][0]))
        y_var = c2.selectbox(t("Variabel Y"), parameter_numerik,
                             index=parameter_numerik.index(pasangan[0][1]))
        fig_xy, ax_xy = plt.subplots(figsize=(8, 5))
        ax_xy.scatter(df_filter[x_var], df_filter[y_var], color="#0284c7")
        ax_xy.set_xlabel(t(x_var))
        ax_xy.set_ylabel(t(y_var))
        ax_xy.set_title(t(f"{y_var} terhadap {x_var}"))
        ax_xy.grid(True, linestyle=":", alpha=0.6)
        st.pyplot(fig_xy, use_container_width=True)
        tampilkan_tombol_download_figure(
            fig_xy,
            f"aquasense_statistik_{y_var}_terhadap_{x_var}",
            f"stat_xy_{nama_file_aman(y_var)}_{nama_file_aman(x_var)}",
        )


elif menu_aktif == "🗺️ Spatial Visualization":
    st.subheader(t("Spatial Visualization"))
    st.markdown(t("#### Pengaturan Peta"))
    c1, c2, c3 = st.columns(3)
    sistem_grid = c1.radio(
        t("Sistem koordinat grid"), ["UTM", "DMS"], horizontal=True,
        key="map_sistem_grid",
    )
    zona_utm = c2.selectbox(
        t("Zona UTM"), ["48S", "49S", "50S"], index=1,
        key="map_zona_utm",
    )
    crs_sumber = c3.selectbox(
        t("CRS sumber koordinat"),
        ["EPSG:4326 (WGS84)", "EPSG:3857 (Web Mercator)", "EPSG:32748 (UTM 48S)",
         "EPSG:32749 (UTM 49S)", "EPSG:32750 (UTM 50S)"],
        index=0,
        key="map_crs_sumber",
    )
    c1, c2, c3, c4 = st.columns(4)
    colormap = c1.selectbox(
        t("Colormap"), ["viridis", "cividis", "YlGnBu", "RdYlBu", "plasma"],
        index=0, key="map_colormap",
    )
    ukuran_simbol = c2.slider(
        t("Ukuran simbol titik"), 20, 180, 70, key="map_ukuran_simbol",
    )
    tampil_label = c3.checkbox(
        "Tampilkan label ID sumur", value=False, key="map_tampil_label",
    )
    resolusi_grid = c4.slider(
        t("Resolusi interpolasi"), 40, 180, 100, key="map_resolusi_grid",
    )
    interval_contur = c4.slider(
        t("Jumlah kelas kontur"), 5, 30, 12, key="map_interval_contur",
    )

    df_spatial = df_filter.copy()
    df_spatial["Latitude"] = pd.to_numeric(df_spatial["Latitude"], errors="coerce")
    df_spatial["Longitude"] = pd.to_numeric(df_spatial["Longitude"], errors="coerce")
    valid_spatial = (
        np.isfinite(df_spatial["Latitude"])
        & np.isfinite(df_spatial["Longitude"])
        & df_spatial["Latitude"].between(-90, 90)
        & df_spatial["Longitude"].between(-180, 180)
    )
    df_spatial = df_spatial.loc[valid_spatial].copy()

    if df_spatial.empty:
        st.warning(
            t("Tidak ada pasangan latitude/longitude geografis yang valid untuk peta. "
            "Periksa kolom koordinat dan CRS sumber pada pengaturan peta.")
        )
    else:
        crs_value = crs_sumber.split()[0]
        try:
            x_grid, y_grid, crs_grid = konversi_koordinat(
                df_spatial, crs_value, sistem_grid, zona_utm
            )
        except (pyproj.exceptions.ProjError, ValueError) as exc:
            st.warning(t(f"Transformasi koordinat gagal: {exc}"))
            x_grid = df_spatial["Longitude"].to_numpy()
            y_grid = df_spatial["Latitude"].to_numpy()
            crs_grid = "EPSG:4326 WGS84"

        jenis_peta = st.selectbox(
            t("Jenis peta"),
            ["Peta Kualitas Air", "Peta Kontur Elevasi MAT",
             "Peta Interpolasi IDW", "Peta Karakteristik Akuifer",
             "Peta Persebaran Litologi (Nearest Neighbor)",
             "Peta Persebaran Jenis Akuifer (Nearest Neighbor)"],
            index=2,
            format_func=t,
        )
        fig_spatial = None
        peringatan_interpolasi = None
        kolom_numerik = df_spatial.select_dtypes(include=np.number).columns.tolist()
        parameter_kualitas = ["pH", "TDS_mgL", "EC_uScm", "Temperatur_C"]
        kolom_non_kualitas = {
            "Latitude", "Longitude", "Elevasi_m", "Kedalaman_MAT_m",
            "Elevasi_MAT_m", "Ketebalan_Akuifer_m",
            "Konduktivitas_Hidraulik_m_hari",
        }
        parameter_kualitas.extend(
            kolom for kolom in kolom_numerik
            if kolom not in parameter_kualitas
            and kolom not in kolom_non_kualitas
            and not any(
                kata in nama_kolom_normal(kolom)
                for kata in (
                    "akuifer", "aquifer", "transmiss", "permeabil",
                    "porositas", "thickness", "storativity", "specificyield",
                )
            )
        )
        parameter_akuifer_numerik = [
            "Konduktivitas_Hidraulik_m_hari",
            "Ketebalan_Akuifer_m",
            "Kedalaman_MAT_m",
        ]
        kata_kunci_akuifer = (
            "akuifer", "aquifer", "konduktiv", "hydraulic", "transmiss",
            "permeabil", "porositas", "storativity", "specificyield",
        )
        parameter_akuifer_numerik.extend(
            kolom for kolom in kolom_numerik
            if kolom not in parameter_akuifer_numerik
            and kolom not in parameter_kualitas
            and any(kata in nama_kolom_normal(kolom) for kata in kata_kunci_akuifer)
        )

        if jenis_peta == "Peta Kualitas Air":
            parameter_peta = st.selectbox(
                t("Parameter kualitas air"),
                parameter_kualitas,
            )
            fig_spatial, peringatan_interpolasi = buat_peta_interpolasi(
                df_spatial, parameter_peta, sistem_grid, x_grid, y_grid, crs_grid,
                colormap, resolusi_grid, tampil_label,
                judul=f"Peta Interpolasi Kualitas Air - {parameter_peta}",
            )
        elif jenis_peta == "Peta Kontur Elevasi MAT":
            fig_spatial, peringatan_interpolasi = buat_peta_kontur(
                df_spatial, sistem_grid, x_grid, y_grid, crs_grid, interval_contur,
                resolusi_grid,
            )
        elif jenis_peta == "Peta Interpolasi IDW":
            parameter_peta = st.selectbox(
                t("Parameter interpolasi"),
                parameter_kualitas,
            )
            fig_spatial, peringatan_interpolasi = buat_peta_interpolasi(
                df_spatial, parameter_peta, sistem_grid, x_grid, y_grid, crs_grid,
                colormap, resolusi_grid, tampil_label,
                judul=f"Peta Interpolasi IDW - {parameter_peta}",
            )
        elif jenis_peta in [
            "Peta Persebaran Litologi (Nearest Neighbor)",
            "Peta Persebaran Jenis Akuifer (Nearest Neighbor)",
        ]:
            parameter_peta = (
                "Litologi"
                if jenis_peta == "Peta Persebaran Litologi (Nearest Neighbor)"
                else "Jenis_Akuifer"
            )
            fig_spatial, peringatan_interpolasi = (
                buat_peta_kategorikal_nearest_neighbor(
                    df_spatial, parameter_peta, sistem_grid, x_grid, y_grid,
                    crs_grid, zona_utm, resolusi_grid, ukuran_simbol,
                    tampil_label, warna_kategori_spasial(df_spatial),
                )
            )
            st.info(
                t("Nearest Neighbor menggunakan jarak pada CRS terproyeksi. "
                "Sebaran kategori adalah estimasi indikatif, bukan batas "
                "geologi/akuifer yang telah diverifikasi.")
            )
        else:
            parameter_peta = st.selectbox(
                t("Parameter karakteristik"),
                ["Jenis_Akuifer", "Litologi"] + parameter_akuifer_numerik,
            )
            if parameter_peta in ["Jenis_Akuifer", "Litologi"]:
                fig_spatial, peringatan_interpolasi = (
                    buat_peta_kategorikal_nearest_neighbor(
                        df_spatial, parameter_peta, sistem_grid, x_grid, y_grid,
                        crs_grid, zona_utm, resolusi_grid, ukuran_simbol,
                        tampil_label, warna_kategori_spasial(df_spatial),
                    )
                )
                st.info(
                    t("Nearest Neighbor menggunakan jarak pada CRS terproyeksi. "
                    "Sebaran kategori adalah estimasi indikatif, bukan batas "
                    "geologi/akuifer yang telah diverifikasi.")
                )
            else:
                fig_spatial, peringatan_interpolasi = buat_peta_interpolasi(
                    df_spatial, parameter_peta, sistem_grid, x_grid, y_grid, crs_grid,
                    colormap, resolusi_grid, tampil_label,
                    judul=f"Peta Interpolasi Karakteristik Akuifer - {parameter_peta}",
                )

        st.pyplot(fig_spatial, use_container_width=True)
        if peringatan_interpolasi:
            st.warning(t(peringatan_interpolasi))
        st.markdown(t("#### Unduhan peta"))
        nama_peta = f"aquasense_{jenis_peta}"
        if jenis_peta in [
            "Peta Kualitas Air", "Peta Interpolasi IDW",
            "Peta Persebaran Litologi (Nearest Neighbor)",
            "Peta Persebaran Jenis Akuifer (Nearest Neighbor)",
        ]:
            nama_peta += f"_{parameter_peta}"
        elif jenis_peta == "Peta Karakteristik Akuifer":
            nama_peta += f"_{parameter_peta}"
        tampilkan_tombol_download_figure(
            fig_spatial,
            nama_peta,
            "spatial_peta",
        )

    st.markdown(t("#### Grafik Hubungan Hidrogeologi"))
    jenis_grafik = st.selectbox(
        t("Pilih grafik"),
        ["Kedalaman MAT terhadap TDS", "TDS terhadap EC",
         "Ketebalan terhadap Konduktivitas", "pH berdasarkan Litologi"],
        format_func=t,
    )
    fig_hidro = buat_grafik_hidrogeologi(df_filter, jenis_grafik)
    st.pyplot(fig_hidro, use_container_width=True)
    tampilkan_tombol_download_figure(
        fig_hidro,
        f"aquasense_{jenis_grafik}",
        "spatial_grafik_hidrogeologi",
    )


elif menu_aktif == "💧 Hydrogeological Interpretation":
    st.subheader(t("Hydrogeological Interpretation"))
    narasi = buat_interpretasi_hidrogeologi(df_filter, DATABASE_SEKUNDER)
    st.markdown(t(narasi))

    st.markdown(t("#### Ekspor data dan laporan"))
    st.download_button(
        t("Download Dataset Hasil Cleaning (.csv)"),
        data=df_bersih.to_csv(index=False).encode("utf-8"),
        file_name="aquasense_dataset_bersih.csv",
        mime="text/csv",
    )
    laporan_statistik = buat_laporan_statistik(df_filter)
    st.download_button(
        t("Download Laporan Statistik (.txt)"),
        data=laporan_statistik,
        file_name="aquasense_laporan_statistik.txt",
        mime="text/plain",
    )
    st.download_button(
        t("Download Hasil Interpretasi (.txt)"),
        data=narasi,
        file_name="aquasense_interpretasi_hidrogeologi.txt",
        mime="text/plain",
    )
    laporan_gabungan = laporan_statistik + "\n\n" + narasi
    st.download_button(
        t("Download Laporan Gabungan (.txt)"),
        data=laporan_gabungan,
        file_name="aquasense_laporan_gabungan.txt",
        mime="text/plain",
    )

    st.markdown(t("#### Produk bantuan"))
    st.write(
        t("**Ekspor peta:** Gunakan tombol di Spatial Visualization untuk menghasilkan "
        "PNG 300 DPI, JPG 300 DPI, atau PDF. Pengaturan UTM/DMS aktif tetap dipertahankan.")
    )
    st.write(
        t("**Mengubah sistem koordinat:** Pilih UTM untuk Easting/Northing dan zona "
        "48S/49S/50S, atau pilih DMS untuk derajat-menit-detik WGS84.")
    )


elif menu_aktif == "📚 Reference Database":
    st.subheader(t("Reference Database"))
    st.markdown(
        t("Jelajahi konsep geologi dan hidrogeologi, metode, rumus, klasifikasi, "
        "serta sumber yang dapat ditelusuri. Ringkasan ini bersifat edukatif dan "
        "tidak menggantikan pemetaan, pengujian lapangan, atau standar yang berlaku.")
    )

    domain_counts = {
        domain: sum(entry["domain"] == domain for entry in REFERENCE_ENTRIES)
        for domain in ("Geological Reference", "Hydrogeological Reference")
    }
    domain_columns = st.columns(2)
    domain_descriptions = (
        "Mineralogi, petrologi, stratigrafi, struktur, geomorfologi, geologi teknik, vulkanologi, dan geologi ekonomi.",
        "Sistem akuifer, parameter hidraulik, aliran, kualitas air, imbuhan, kontaminasi, pemetaan, dan pengelolaan.",
    )
    for column, domain, description in zip(
        domain_columns, domain_counts, domain_descriptions
    ):
        with column.container(border=True):
            st.markdown(t(f"#### {domain}"))
            st.metric(t("Topik tersedia"), domain_counts[domain])
            st.caption(t(description))

    recommended_topics = recommend_reference_topics(df_filter)
    if recommended_topics:
        with st.expander(t("Rekomendasi berdasarkan kolom dataset aktif"), expanded=True):
            st.caption(
                t("Saran hanya dipicu oleh kolom berisi data pada dataset terfilter; "
                "ini bukan interpretasi otomatis atau verifikasi geologi.")
            )
            st.markdown(t(" · ".join(f"**{topic}**" for topic in recommended_topics)))

    domains = ["Semua kategori"] + sorted(domain_counts)
    selected_domain_label = st.selectbox(
        t("Kategori utama"), domains, key="reference_domain", format_func=t
    )
    selected_domain = (
        "" if selected_domain_label == "Semua kategori" else selected_domain_label
    )
    subcategories = sorted(
        {
            entry["subcategory"]
            for entry in REFERENCE_ENTRIES
            if not selected_domain or entry["domain"] == selected_domain
        }
    )
    selected_subcategory_label = st.selectbox(
        t("Subkategori"),
        ["Semua subkategori"] + subcategories,
        key="reference_subcategory",
        format_func=t,
    )
    selected_subcategory = (
        ""
        if selected_subcategory_label == "Semua subkategori"
        else selected_subcategory_label
    )

    candidate_entries = filter_reference_entries(
        domain=selected_domain,
        subcategory=selected_subcategory,
    )
    keyword_options = sorted(
        {keyword for entry in candidate_entries for keyword in entry["keywords"]}
    )
    filter_columns = st.columns([2, 1])
    with filter_columns[0]:
        reference_query = st.text_input(
            t("Cari topik, istilah, metode, aplikasi, atau penulis sumber"),
            placeholder="Contoh: groundwater flow, Darcy, Earle",
            key="reference_search",
        )
    with filter_columns[1]:
        selected_keywords = st.multiselect(
            t("Filter kata kunci"),
            options=keyword_options,
            key="reference_keywords",
        )

    matching_entries = filter_reference_entries(
        query=reference_query,
        domain=selected_domain,
        subcategory=selected_subcategory,
        keywords=selected_keywords,
    )
    st.caption(t(f"{len(matching_entries)} topik sesuai filter."))

    if not matching_entries:
        st.info(t("Tidak ada topik yang cocok. Ubah kata pencarian atau filter."))
    else:
        st.markdown(t("#### Jelajahi topik"))
        for start in range(0, min(len(matching_entries), 9), 3):
            topic_columns = st.columns(3)
            for column, entry in zip(
                topic_columns, matching_entries[start:start + 3]
            ):
                with column.container(border=True):
                    st.markdown(t(f"**{entry['title']}**"))
                    st.caption(t(entry["subcategory"]))
                    st.write(t(entry["summary"]))

        selected_title = st.selectbox(
            t("Buka detail topik"),
            options=[entry["title"] for entry in matching_entries],
            key="reference_topic",
        )
        selected_entry = next(
            entry for entry in matching_entries if entry["title"] == selected_title
        )

        st.markdown(t("---"))
        st.markdown(t(f"### {selected_entry['title']}"))
        st.caption(
            t(f"{selected_entry['domain']} · {selected_entry['subcategory']}")
        )
        st.markdown(t("#### Definisi / ringkasan"))
        st.write(t(selected_entry["summary"]))
        st.markdown(t("#### Penjelasan"))
        st.write(t(selected_entry["explanation"]))
        st.markdown(t("#### Signifikansi dan hubungan hidrogeologi"))
        st.write(t(selected_entry["significance"]))

        if selected_entry["equation"]:
            st.markdown(t("#### Persamaan"))
            st.latex(selected_entry["equation"])
            st.caption(t(selected_entry["variables"]))

        if selected_entry["classifications"]:
            st.markdown(t("#### Klasifikasi / konsep terkait"))
            for label, detail in selected_entry["classifications"]:
                st.markdown(t(f"- **{label}:** {detail}"))

        st.markdown(t("#### Aplikasi"))
        for application in selected_entry["applications"]:
            st.markdown(t(f"- {application}"))

        if selected_entry["related"]:
            st.markdown(t("#### Topik terkait"))
            st.markdown(t(" · ".join(selected_entry["related"])))

        if selected_entry["limitations"]:
            st.info(t(f"**Batas interpretasi:** {selected_entry['limitations']}"))

        st.markdown(t("#### Referensi dan sumber"))
        for source_id in selected_entry["sources"]:
            source = REFERENCE_SOURCES[source_id]
            st.markdown(t(f"- {source['citation']}"))
            st.caption(t(source["coverage"]))
            st.markdown(t(f"[Buka sumber asli]({source['url']})"))

    with st.expander(t("Acuan ringkas yang sudah ada di AquaSense")):
        st.warning(
            t("Nilai berikut diwarisi dari logika aplikasi yang sudah ada. "
            "Anggap sebagai acuan internal awal, bukan batas universal, "
            "rekomendasi kesehatan, atau pengganti standar resmi terkini.")
        )
        referensi_df = pd.DataFrame(
            [
                {"Acuan internal": nama, "Nilai / interpretasi": nilai}
                for nama, nilai in DATABASE_SEKUNDER.items()
            ]
        )
        st.dataframe(localized_dataframe(referensi_df), use_container_width=True, hide_index=True)
    st.caption(
        t("Ringkasan topik ditulis ulang untuk pembelajaran. Sumber umum atau regional "
        "tidak membuktikan formasi, litologi, umur, struktur, maupun kondisi akuifer "
        "pada lokasi dataset tanpa data geologi yang sesuai.")
    )
