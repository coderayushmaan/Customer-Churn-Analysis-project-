# ============================================================
# CUSTOMER CHURN ANALYSIS — PYTHON EDA
# Project by: Ayushmaan Pandey | BCA, CSJMU Kanpur
# Dataset: 1,000 Telecom Customers | India
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import warnings
warnings.filterwarnings('ignore')

df = pd.read_csv('customer_churn_data.csv')
print(f"Dataset: {df.shape[0]} rows × {df.shape[1]} columns")

churned   = df[df['Churn'] == 1]
retained  = df[df['Churn'] == 0]
churn_rate = df['Churn'].mean() * 100

print(f"\nTotal Customers : {len(df):,}")
print(f"Churned         : {len(churned):,} ({churn_rate:.1f}%)")
print(f"Retained        : {len(retained):,} ({100-churn_rate:.1f}%)")
print(f"Avg Monthly Charge (Churned)  : ₹{churned['Monthly_Charge_INR'].mean():.0f}")
print(f"Avg Monthly Charge (Retained) : ₹{retained['Monthly_Charge_INR'].mean():.0f}")
print(f"Avg Tenure (Churned)  : {churned['Tenure_Months'].mean():.1f} months")
print(f"Avg Tenure (Retained) : {retained['Tenure_Months'].mean():.1f} months")

# ── Plot Setup ───────────────────────────────────────────────
fig = plt.figure(figsize=(20, 24))
fig.patch.set_facecolor('#0D1117')
bg    = '#161B22'
text  = '#E0E0E0'
grid  = '#2D2D2D'
blue  = '#2196F3'
red   = '#F44336'
green = '#4CAF50'
orange= '#FF9800'
purple= '#9C27B0'
teal  = '#00BCD4'
yellow= '#FFC107'

def style_ax(ax, title):
    ax.set_facecolor(bg)
    ax.tick_params(colors=text, labelsize=9)
    ax.set_title(title, color=text, fontsize=12, fontweight='bold', pad=12)
    ax.grid(axis='y', color=grid, linewidth=0.5)
    for sp in ax.spines.values(): sp.set_edgecolor(grid)

fig.suptitle('CUSTOMER CHURN ANALYSIS DASHBOARD\nAyushmaan Pandey | Data Analyst Project | Telecom Industry',
             color='white', fontsize=18, fontweight='bold', y=0.98)

# KPI Cards
kpis = [
    ('Total Customers', f'{len(df):,}',          blue),
    ('Churn Rate',      f'{churn_rate:.1f}%',     red),
    ('Churned',         f'{len(churned):,}',       orange),
    ('Retained',        f'{len(retained):,}',      green),
    ('Avg Tenure (Churn)', f'{churned["Tenure_Months"].mean():.0f} mo', purple),
    ('Revenue at Risk', f'₹{churned["Monthly_Charge_INR"].sum()/1e5:.1f}L/mo', red),
]
for i, (lbl, val, color) in enumerate(kpis):
    ax = fig.add_axes([0.02 + i*0.163, 0.91, 0.15, 0.055])
    ax.set_facecolor(bg); ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis('off')
    ax.add_patch(plt.Rectangle((0,0),0.05,1, color=color))
    ax.text(0.12, 0.62, lbl, color=text, fontsize=8, transform=ax.transAxes)
    ax.text(0.12, 0.15, val, color=color, fontsize=14, fontweight='bold', transform=ax.transAxes)

# 1. Churn Distribution Pie
ax1 = fig.add_subplot(4, 2, 1)
sizes = [len(retained), len(churned)]
colors_pie = [green, red]
wedges, texts, autotexts = ax1.pie(sizes, labels=['Retained','Churned'],
    colors=colors_pie, autopct='%1.1f%%', startangle=90,
    textprops={'color': text, 'fontsize': 10},
    wedgeprops={'edgecolor': bg, 'linewidth': 2})
for at in autotexts: at.set_color('white'); at.set_fontsize(11)
ax1.set_facecolor(bg)
ax1.set_title('📊 Overall Churn Distribution', color=text, fontsize=12, fontweight='bold', pad=12)

# 2. Churn by Contract Type
ax2 = fig.add_subplot(4, 2, 2)
contract_churn = df.groupby('Contract_Type')['Churn'].mean() * 100
bars = ax2.bar(contract_churn.index, contract_churn.values,
               color=[red, orange, green], alpha=0.85)
for bar, val in zip(bars, contract_churn.values):
    ax2.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.5,
             f'{val:.1f}%', ha='center', color=text, fontsize=10, fontweight='bold')
ax2.set_ylabel('Churn Rate %', color=text, fontsize=9)
ax2.axhline(churn_rate, color=yellow, linewidth=1.5, linestyle='--', label=f'Avg: {churn_rate:.1f}%')
ax2.legend(facecolor=bg, labelcolor=text, fontsize=8)
style_ax(ax2, '📋 Churn Rate by Contract Type')

# 3. Churn by Plan
ax3 = fig.add_subplot(4, 2, 3)
plan_churn = df.groupby('Plan')['Churn'].mean() * 100
bars3 = ax3.bar(plan_churn.index, plan_churn.values,
                color=[red, orange, green], alpha=0.85)
for bar, val in zip(bars3, plan_churn.values):
    ax3.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.5,
             f'{val:.1f}%', ha='center', color=text, fontsize=10, fontweight='bold')
ax3.set_ylabel('Churn Rate %', color=text, fontsize=9)
ax3.axhline(churn_rate, color=yellow, linewidth=1.5, linestyle='--', label=f'Avg: {churn_rate:.1f}%')
ax3.legend(facecolor=bg, labelcolor=text, fontsize=8)
style_ax(ax3, '💳 Churn Rate by Plan Type')

# 4. Tenure Distribution
ax4 = fig.add_subplot(4, 2, 4)
ax4.hist(retained['Tenure_Months'], bins=20, alpha=0.7, color=green, label='Retained')
ax4.hist(churned['Tenure_Months'],  bins=20, alpha=0.7, color=red,   label='Churned')
ax4.set_xlabel('Tenure (Months)', color=text, fontsize=9)
ax4.set_ylabel('Number of Customers', color=text, fontsize=9)
ax4.legend(facecolor=bg, labelcolor=text, fontsize=9)
style_ax(ax4, '📅 Tenure Distribution: Churned vs Retained')

# 5. Support Tickets vs Churn
ax5 = fig.add_subplot(4, 2, 5)
ticket_churn = df.groupby('Support_Tickets')['Churn'].mean() * 100
ax5.plot(ticket_churn.index, ticket_churn.values, color=red,
         linewidth=2.5, marker='o', markersize=6)
ax5.fill_between(ticket_churn.index, ticket_churn.values, alpha=0.15, color=red)
ax5.set_xlabel('Number of Support Tickets', color=text, fontsize=9)
ax5.set_ylabel('Churn Rate %', color=text, fontsize=9)
style_ax(ax5, '🎫 Support Tickets vs Churn Rate')

# 6. Churn by Location (Top 5)
ax6 = fig.add_subplot(4, 2, 6)
loc_churn = df.groupby('Location')['Churn'].mean().sort_values(ascending=False) * 100
bar_cols = [red if v > churn_rate else green for v in loc_churn.values]
bars6 = ax6.barh(loc_churn.index, loc_churn.values, color=bar_cols, alpha=0.85)
ax6.axvline(churn_rate, color=yellow, linewidth=1.5, linestyle='--')
for bar, val in zip(bars6, loc_churn.values):
    ax6.text(val+0.3, bar.get_y()+bar.get_height()/2,
             f'{val:.1f}%', va='center', color=text, fontsize=9)
ax6.set_xlabel('Churn Rate %', color=text, fontsize=9)
style_ax(ax6, '📍 Churn Rate by City')

# 7. Age Group Analysis
ax7 = fig.add_subplot(4, 2, 7)
df['Age_Group'] = pd.cut(df['Age'], bins=[17,25,35,45,55,65],
                          labels=['18-25','26-35','36-45','46-55','56-65'])
age_churn = df.groupby('Age_Group', observed=True)['Churn'].mean() * 100
bars7 = ax7.bar(age_churn.index.astype(str), age_churn.values,
                color=[blue, teal, orange, red, purple], alpha=0.85)
for bar, val in zip(bars7, age_churn.values):
    ax7.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.5,
             f'{val:.1f}%', ha='center', color=text, fontsize=10)
ax7.axhline(churn_rate, color=yellow, linewidth=1.5, linestyle='--', label=f'Avg: {churn_rate:.1f}%')
ax7.set_xlabel('Age Group', color=text, fontsize=9)
ax7.set_ylabel('Churn Rate %', color=text, fontsize=9)
ax7.legend(facecolor=bg, labelcolor=text, fontsize=8)
style_ax(ax7, '👥 Churn Rate by Age Group')

# 8. Monthly Charge Distribution
ax8 = fig.add_subplot(4, 2, 8)
ax8.hist(retained['Monthly_Charge_INR'], bins=20, alpha=0.7, color=green, label='Retained')
ax8.hist(churned['Monthly_Charge_INR'],  bins=20, alpha=0.7, color=red,   label='Churned')
ax8.set_xlabel('Monthly Charge (₹)', color=text, fontsize=9)
ax8.set_ylabel('Number of Customers', color=text, fontsize=9)
ax8.legend(facecolor=bg, labelcolor=text, fontsize=9)
style_ax(ax8, '💰 Monthly Charge: Churned vs Retained')

plt.tight_layout(rect=[0, 0, 1, 0.90])
plt.savefig('/home/claude/churn_project/Churn_Dashboard_Ayushmaan_Pandey.png',
            dpi=150, bbox_inches='tight', facecolor='#0D1117')
plt.close()
print("\n✅ Dashboard saved!")

# Key Insights
print("\n" + "="*55)
print("          KEY CHURN INSIGHTS")
print("="*55)
print(f"1. Overall Churn Rate     : {churn_rate:.1f}%")
print(f"2. Month-to-Month churn   : {df[df['Contract_Type']=='Month-to-Month']['Churn'].mean()*100:.1f}%")
print(f"3. Annual contract churn  : {df[df['Contract_Type']=='Annual']['Churn'].mean()*100:.1f}%")
print(f"4. Basic plan churn       : {df[df['Plan']=='Basic']['Churn'].mean()*100:.1f}%")
print(f"5. Premium plan churn     : {df[df['Plan']=='Premium']['Churn'].mean()*100:.1f}%")
print(f"6. Revenue at risk/month  : ₹{churned['Monthly_Charge_INR'].sum():,.0f}")
print(f"7. Avg tenure churned     : {churned['Tenure_Months'].mean():.1f} months")
print(f"8. Avg tenure retained    : {retained['Tenure_Months'].mean():.1f} months")
print("="*55)
