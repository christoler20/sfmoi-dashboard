# Designing for Stability
### A CalWORKs-Informed Decision Tool for Implementing H.R. 1 Work Requirements in San Francisco

**Prepared for:** San Francisco Mayor's Office of Innovation (MOI)  
**In partnership with:** UC Berkeley Public Interest Clinic Team  
**Policy context:** H.R. 1 — CalFresh & Medi-Cal Work Requirements

---

## Overview

This Streamlit dashboard presents the analytical framework and decision tool for San Francisco's implementation of H.R. 1 federal work requirements. The tool helps the Mayor's Office of Innovation:

- **Identify populations** most at risk of benefit loss under H.R. 1
- **Synthesize CalWORKs outcome patterns** to identify what works
- **Translate those insights** into actionable implementation design choices

The objective is not merely to comply with federal requirements, but to design a system that converts compliance into stability.

---

## Dashboard Pages

### 📋 Executive Summary
Six key findings from CalWORKs Cal-OAR outcome analysis, each with:
- Expandable detail panels with evidence and implications
- Category badges (Risk Analysis, Early Engagement, Supportive Services, Administrative Burden, Training, LEP Vulnerability)
- Data highlights and actionable summaries
- Implementation principles strip

### 🔄 Logic Model
- **Interactive Theory of Change** — Click each of the 5 stages to reveal detailed reasoning, evidence, and design logic
- **Full Logic Model** — Six-column grid from Inputs → Activities → Outputs → Short-term Outcomes → Medium-term Outcomes → Long-term Impact
- If/And/Then theory of change statement

### 🗺️ Stakeholder Map
- **Network visualization** with Plotly — 17 agencies and partners arranged in 5 accountability tiers
- **Click any node** to highlight connections and see full role descriptions, H.R. 1 connection, and key actions
- **Quick-select buttons** for rapid navigation between stakeholders
- **Connected node chips** — click to jump between related stakeholders
- **Tier reference accordion** — all agencies organized by accountability level

---

## Project Structure

```
sfmoi-dashboard/
├── app.py                        # Main Streamlit entry point
├── requirements.txt              # Python dependencies
├── README.md                     # This file
├── .streamlit/
│   └── config.toml              # Streamlit theme and server config
├── data/
│   ├── __init__.py
│   └── content.py               # All dashboard content (findings, ToC, stakeholders, logic model)
├── components/
│   ├── __init__.py
│   ├── executive_summary.py     # Executive Summary page
│   ├── logic_model.py           # Logic Model + Theory of Change page
│   └── stakeholder_map.py       # Stakeholder Map page with Plotly network
└── utils/
    ├── __init__.py
    └── styles.py                # CSS injection, color tokens, helper functions
```

---

## Quick Start

### Prerequisites
- Python 3.10+
- pip

### Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/sfmoi-dashboard.git
cd sfmoi-dashboard

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the dashboard
streamlit run app.py
```

The dashboard opens at `http://localhost:8501`.

---

## Deploy to Streamlit Community Cloud

1. Push this repository to GitHub (public or private)
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Click **New app**
4. Select your repository, branch (`main`), and main file (`app.py`)
5. Click **Deploy**

No additional configuration required — `requirements.txt` and `.streamlit/config.toml` handle everything.

---

## Data & Evidence Base

The dashboard draws on:
- **CalWORKs Cal-OAR** — California's statewide outcome measurement framework for CalWORKs, providing longitudinal employment and earnings data across all counties
- **SF DHS caseload data** — Local demographic and caseload profiling for risk segmentation
- **Federal H.R. 1 regulatory guidance** — Work requirement parameters and qualifying activity definitions

Key Cal-OAR findings powering the implementation design:
| Signal | Finding | Implication |
|--------|---------|-------------|
| Engagement timing | 30–60 day window predicts 12-month outcomes | Front-load navigator resources |
| Admin burden | ~1 in 3 exits are procedural, not non-compliance | Simplify reporting systems |
| Supportive services | 3× retention with childcare + transportation + case management | Services-first design |
| Training vs. rapid placement | +22% earnings at 12 months for structured training | Recognize training as qualifying activity |
| LEP vulnerability | ~30% of SF caseload navigates in second language | Language access is compliance infrastructure |

---

## Risk Tier Model

| Tier | Population Share | Profile | Strategy |
|------|-----------------|---------|----------|
| **Tier 1** — Low Risk | ~40% | Stable employment history | Light-touch monitoring |
| **Tier 2** — Moderate Risk | ~35% | Intermittent work | Light navigator outreach |
| **Tier 3** — High Risk | ~25% | High churn history | Intensive support + proactive exemption screening |

---

## Stakeholder Ecosystem (17 agencies)

| Tier | Agencies |
|------|---------|
| Federal | USDA FNS, CMS/HHS, Dept of Labor |
| State | CDSS, DHCS, CA EDD |
| SF City — Core | HSA/DHS, MOI, OEWD, SF DPH, Board of Supervisors |
| Research & Data | UC Berkeley Data Lab, SF Controller's Office |
| Community Partners | CBO Navigator Network, Legal Aid SF, SF-Marin Food Bank, Immigrant Rights Coalition |

---

## Contributing

This dashboard is a living tool intended to evolve as implementation data becomes available. To propose updates:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/update-stakeholders`)
3. Commit your changes (`git commit -m 'Add updated Cal-OAR findings'`)
4. Push the branch (`git push origin feature/update-stakeholders`)
5. Open a Pull Request

---

## Contact

**SF Mayor's Office of Innovation**  
City Hall, Room 311, San Francisco, CA 94102  
[innovation.sfgov.org](https://innovation.sfgov.org)

**UC Berkeley Public Interest Clinic Team  **  
Goldman School of Public Policy  
[gspp.berkeley.edu](https://gspp.berkeley.edu)

---

*Designing for Stability — H.R. 1 Implementation Planning · 2025*
