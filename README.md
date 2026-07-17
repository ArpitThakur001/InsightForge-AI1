# InsightForge AI

An enterprise analytics platform built with Streamlit featuring interactive dashboards, business intelligence, AI-powered insights, and predictive analytics.

## Project Structure

- `streamlit_app.py`
- `requirements.txt`
- `README.md`
- `assets/style.css`
- `assets/logo.png`
- `pages/1_Dashboard.py`
- `pages/2_Analytics.py`
- `pages/3_AI_Insights.py`
- `pages/4_Data.py`
- `pages/5_Settings.py`
- `data/sample.csv`

## Run Locally

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Deploy on Streamlit Cloud

1. Push this repository to GitHub as `InsightForge-AI`.
2. Create a new app on Streamlit Cloud.
3. Select the repository.
4. Set the main file path to `streamlit_app.py`.
5. Deploy.

## What You Get

- Glassmorphism dashboard styling
- Dark-first premium UI with a theme toggle
- Plotly revenue, customer, pie, bar, and forecast charts
- File upload and CSV download support
- Sample dataset for immediate preview

## Data Expectations

The dashboard works best with a CSV that includes these fields:

- `date`
- `revenue`
- `customers`
- `new_customers`
- `churn_rate`
- `satisfaction`
- `segment`
- `region`
- `channel`
- `product`

## Notes

- This project is fully Streamlit-based.
- It does not depend on React, Vite, Node.js, Express, TypeScript, Firebase, Tailwind, or Docker.
- The design system and code were created to be original and distinct.
