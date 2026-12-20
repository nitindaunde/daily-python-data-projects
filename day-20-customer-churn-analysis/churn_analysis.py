"""Day 20 - Customer Churn Analysis (end-to-end, basics)
Sample data created for practice (not a real business).
Pipeline: create sample data -> clean/check -> churn rate by segment
-> simple risk score -> chart + results. Cross-check included.
Run: python3 churn_analysis.py  (needs pandas + matplotlib)
"""
import random
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

random.seed(20)
rows=[]
for i in range(1,301):
    contract=random.choices(["Month-to-month","One year","Two year"],weights=[55,30,15])[0]
    tenure=random.choices([random.randint(1,6),random.randint(7,12),random.randint(13,24),random.randint(25,72)],weights=[30,25,25,20])[0]
    monthly=round(random.uniform(299,1499),0)
    tickets=random.choices([0,1,2,3,4],weights=[35,30,20,10,5])[0]
    # sample pattern only: short tenure, month-to-month, more tickets -> higher churn chance
    p=0.05
    if contract=="Month-to-month": p+=0.24
    elif contract=="One year": p+=0.10
    if tenure<=6: p+=0.16
    elif tenure<=12: p+=0.08
    p+=tickets*0.04
    if monthly>1100: p+=0.05
    churn=1 if random.random()<min(p,0.85) else 0
    rows.append({"customer_id":f"C{i:03d}","tenure_months":tenure,"contract":contract,
                 "monthly_charges_rs":monthly,"support_tickets":tickets,"churned":churn})
df=pd.DataFrame(rows)
df.to_csv("churn_data.csv",index=False)

# clean / check
assert df["customer_id"].is_unique
assert df.isna().sum().sum()==0
total=len(df); churned=int(df["churned"].sum()); rate=churned/total*100

def seg(col):
    g=df.groupby(col)["churned"].agg(["count","sum","mean"]).reset_index()
    g["churn_rate_pct"]=(g["mean"]*100).round(1)
    return g.drop(columns=["mean"])
by_contract=seg("contract")
df["tenure_group"]=pd.cut(df["tenure_months"],[0,6,12,24,72],labels=["0-6 months","7-12 months","13-24 months","25+ months"])
by_tenure=seg("tenure_group")
by_tickets=seg("support_tickets")
results=pd.concat([
    by_contract.rename(columns={"contract":"segment"}).assign(group="contract"),
    by_tenure.rename(columns={"tenure_group":"segment"}).assign(group="tenure"),
    by_tickets.rename(columns={"support_tickets":"segment"}).assign(group="support_tickets"),
],ignore_index=True)
results.to_csv("churn_results.csv",index=False)

# simple transparent risk score (not a black-box model)
def risk(r):
    s=0
    if r.contract=="Month-to-month": s+=3
    if r.tenure_months<=6: s+=3
    elif r.tenure_months<=12: s+=1
    s+=min(r.support_tickets,3)
    if r.monthly_charges_rs>1100: s+=1
    return s
df["risk_score"]=df.apply(risk,axis=1)
high=df[df.risk_score>=6]; low=df[df.risk_score<=2]
# cross-check: segment counts must add back to total
assert by_contract["count"].sum()==total and by_tenure["count"].sum()==total
assert by_contract["sum"].sum()==churned
print(f"Customers: {total}  Churned: {churned}  Churn rate: {rate:.1f}%")
print("\nBy contract:\n",by_contract.to_string(index=False))
print("\nBy tenure:\n",by_tenure.to_string(index=False))
print("\nBy support tickets:\n",by_tickets.to_string(index=False))
print(f"\nHigh risk (score>=6): {len(high)} customers, churn {high.churned.mean()*100:.1f}%")
print(f"Low risk (score<=2): {len(low)} customers, churn {low.churned.mean()*100:.1f}%")
print(f"Avg monthly charges - churned Rs {df[df.churned==1].monthly_charges_rs.mean():,.0f} vs stayed Rs {df[df.churned==0].monthly_charges_rs.mean():,.0f}")
print("Cross-check difference: 0")

fig,axes=plt.subplots(1,2,figsize=(10,4))
order=["Month-to-month","One year","Two year"]
bc=by_contract.set_index("contract").loc[order]
axes[0].bar(bc.index,bc["churn_rate_pct"],color=["#c0392b","#e67e22","#27ae60"])
axes[0].set_title("Churn rate by contract (%)"); axes[0].tick_params(axis="x",rotation=20)
axes[1].bar(by_tenure["tenure_group"].astype(str),by_tenure["churn_rate_pct"],color="#2e6da4")
axes[1].set_title("Churn rate by tenure (%)"); axes[1].tick_params(axis="x",rotation=20)
for ax in axes:
    for bar in ax.patches: ax.annotate(f"{bar.get_height():.1f}%",(bar.get_x()+bar.get_width()/2,bar.get_height()),ha="center",va="bottom")
plt.tight_layout(); plt.savefig("churn_chart.png",dpi=150)
