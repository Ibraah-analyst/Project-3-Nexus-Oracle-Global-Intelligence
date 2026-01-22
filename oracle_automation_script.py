import pandas as pd
import requests
import time
import os
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# --- 1. CONFIGURATION ---
RAPID_API_KEY = "RAPID_API_KEY" 
OUTPUT_DIR = "Oracle_Final_Results"
# Mapping full names to codes to help the API find data more effectively
COUNTRIES = {
    "USA": "us", 
    "United Kingdom": "gb", 
    "United Arab Emirates": "ae", 
    "Canada": "ca", 
    "Germany": "de"
}
TARGET_ROLES = ["Operations Manager", "Project Manager", "Compliance Officer", "Supply Chain Lead", "HR Director"]

# --- 2. THE SCRAPING ENGINE (Generates 1_raw_data.csv) ---
def fetch_market_data():
    all_jobs = []
    url = "https://jsearch.p.rapidapi.com/search"
    headers = {"X-RapidAPI-Key": RAPID_API_KEY, "X-RapidAPI-Host": "jsearch.p.rapidapi.com"}

    print(f"📡 Initiating Global Scrape for {len(TARGET_ROLES)} roles...")
    for role in TARGET_ROLES:
        for country_name, country_code in COUNTRIES.items():
            print(f"   🔍 Searching for {role} in {country_name}...")
            # Broadening the query to ensure we get results for Germany/Compliance
            querystring = {"query": f"{role}", "location": country_name, "num_pages": "1"}
            try:
                response = requests.get(url, headers=headers, params=querystring)
                data = response.json().get('data', [])
                if not data:
                    print(f"      ⚠️ No data returned for {role} in {country_name}")
                    continue
                for job in data:
                    job['Target_Role'] = role
                    job['Country'] = country_name
                    all_jobs.append(job)
                time.sleep(1.2) 
            except Exception as e:
                print(f"   ⚠️ Error fetching {role}: {e}")
    
    df = pd.DataFrame(all_jobs)
    if not df.empty:
        df.to_csv(f"{OUTPUT_DIR}/1_raw_data.csv", index=False)
        # Also saving as the vibe_matrix as requested
        df.to_csv(f"{OUTPUT_DIR}/4_oracal_vibe_matrix.csv", index=False)
    return df

# --- 3. THE ANALYTICS ENGINE (Generates 2_enriched_matrix.csv & 3_final_salary_report.csv) ---
def enrich_data(df):
    print("🧠 Running NLP Competency Matrix & Salary Synthesis...")
    
    # NLP Skill Flags
    desc_col = 'job_description' if 'job_description' in df.columns else 'description'
    if desc_col in df.columns:
        df['Methodologies'] = df[desc_col].str.contains('Agile|Scrum|Six Sigma|Lean', case=False, na=False).astype(int)
        df['Tech_Stack'] = df[desc_col].str.contains('ERP|SQL|Python|Oracle|SAP', case=False, na=False).astype(int)
        df['Leadership'] = df[desc_col].str.contains('Management|Strategy|Leading|Head', case=False, na=False).astype(int)
    else:
        df['Methodologies'], df['Tech_Stack'], df['Leadership'] = 0, 0, 0
    
    df['Total_Skills'] = df[['Methodologies', 'Tech_Stack', 'Leadership']].sum(axis=1)
    df.to_csv(f"{OUTPUT_DIR}/2_enriched_matrix.csv", index=False)

    # Seniority Mapping
    def get_level(title):
        t = str(title).lower()
        if any(x in t for x in ['director', 'head', 'vp', 'executive']): return "Level 3 (Executive)"
        if any(x in t for x in ['manager', 'lead', 'senior']): return "Level 2 (Management)"
        return "Level 1 (Professional)"
    
    df['Seniority_Level'] = df['job_title'].apply(get_level)

    # Salary Synthesis
    ANCHORS = {"Operations Manager": 110000, "Project Manager": 115000, "Compliance Officer": 120000, 
               "Supply Chain Lead": 130000, "HR Director": 160000}
    COEFFS = {"USA": 1.0, "United Kingdom": 0.88, "Canada": 0.84, "United Arab Emirates": 0.78, "Germany": 0.92}

    def calc_salary(row):
        base = ANCHORS.get(row['Target_Role'], 100000)
        mult = COEFFS.get(row['Country'], 0.80)
        salary = base * mult
        if row['Seniority_Level'] == "Level 3 (Executive)": salary *= 1.5
        if row['Seniority_Level'] == "Level 1 (Professional)": salary *= 0.7
        return round(salary, -2)

    df['Salary_Mid'] = df.apply(calc_salary, axis=1)
    df.to_csv(f"{OUTPUT_DIR}/3_final_salary_report.csv", index=False)
    return df

# --- 4. THE VISUALIZATION ENGINE (Generates 4_Oracle_Interactive_Dashboard.html) ---
def create_dashboard(df):
    print("🌐 Building Interactive HTML Dashboard...")
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=("Salary Midpoint by Country", "Skill Density Heatmap", "Salary by Seniority", "Skill Complexity ROI"),
        vertical_spacing=0.15, horizontal_spacing=0.1
    )

    # Bar
    bar_data = df.groupby("Country")["Salary_Mid"].mean().reset_index()
    fig.add_trace(go.Bar(x=bar_data["Country"], y=bar_data["Salary_Mid"], marker_color='teal'), row=1, col=1)
    
    # Heatmap
    h_data = df.groupby("Country")[['Methodologies', 'Tech_Stack', 'Leadership']].mean()
    fig.add_trace(go.Heatmap(z=h_data.values, x=h_data.columns, y=h_data.index, colorscale='Viridis'), row=1, col=2)
    
    # Box
    for lvl in df['Seniority_Level'].unique():
        fig.add_trace(go.Box(y=df[df['Seniority_Level']==lvl]['Salary_Mid'], name=lvl), row=2, col=1)
    
    # Scatter
    fig.add_trace(go.Scatter(x=df["Total_Skills"], y=df["Salary_Mid"], mode='markers', marker=dict(color='orange')), row=2, col=2)

    fig.update_layout(height=900, title_text="NEXUS ORACLE FINAL MARKET REPORT", showlegend=False, template="plotly_white")
    fig.write_html(f"{OUTPUT_DIR}/4_Oracle_Interactive_Dashboard.html")

# --- 5. EXECUTION ---
def run_automation():
    if not os.path.exists(OUTPUT_DIR): os.makedirs(OUTPUT_DIR)
    
    # We check for the raw data file specifically to save credits
    raw_path = f"{OUTPUT_DIR}/1_raw_data.csv"
    if os.path.exists(raw_path) and os.path.getsize(raw_path) > 0:
        print("📂 Found local raw data. Skipping scrape...")
        df = pd.read_csv(raw_path)
    else:
        df = fetch_market_data()
    
    if df.empty:
        print("❌ Error: No data found to process.")
        return

    df = enrich_data(df)
    create_dashboard(df)
    print(f"\n🏆 SUCCESS! Check your folder for all 5 files.")

if __name__ == "__main__":
    run_automation()