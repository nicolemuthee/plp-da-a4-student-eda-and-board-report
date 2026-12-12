"""Build the Duka Electronics interactive dashboard and its two evidence screenshots."""
from pathlib import Path
import json
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
FIG = ROOT / "figures"
FIG.mkdir(exist_ok=True)
RED, GREEN, GREY = "#8E0000", "#0BA184", "#B8B8B8"
df = pd.read_csv(ROOT / "duka_sales.csv", parse_dates=["order_date"])
if "revenue" not in df:
    df["revenue"] = df["quantity"] * df["unit_price"]
df["order_date"] = pd.to_datetime(df["order_date"])
df.to_csv(ROOT / "duka_sales.csv", index=False)

plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,"axes.spines.top":False,"axes.spines.right":False})
fig, axes = plt.subplots(2, 1, figsize=(13, 8), gridspec_kw={"height_ratios":[0.8,2.2]})
fig.patch.set_facecolor("white")
for ax in axes: ax.set_facecolor("white")
revenue, orders = df.revenue.sum(), df.order_id.nunique()
aov = revenue / orders
axes[0].axis("off")
for i, (label, value) in enumerate([("TOTAL REVENUE",f"KES {revenue/1e6:,.1f}M"),("ORDERS",f"{orders:,}"),("AVERAGE ORDER VALUE",f"KES {aov:,.0f}")]):
    x = 0.03 + i*0.33
    axes[0].text(x,0.70,label,transform=axes[0].transAxes,color="#555",fontsize=10,weight="bold")
    axes[0].text(x,0.25,value,transform=axes[0].transAxes,color=RED,fontsize=21,weight="bold")
monthly = df.set_index("order_date").resample("MS").revenue.sum()/1e6
axes[1].plot(monthly.index.strftime("%b"),monthly.values,marker="o",lw=3,color=RED)
axes[1].set_title("Monthly revenue | January–June 2026",loc="left",weight="bold",fontsize=14)
axes[1].set_ylabel("Revenue (KES millions)")
axes[1].grid(axis="y",alpha=.2)
fig.text(.03,.015,"Source: Duka Electronics sales dataset | 1 Jan–29 Jun 2026",color="#666",fontsize=8)
fig.tight_layout(rect=[0,0.04,1,1])
fig.savefig(FIG/"dashboard_1.png",dpi=170,bbox_inches="tight")
plt.close(fig)

fig, axes = plt.subplots(1,2,figsize=(14,7))
for ax in axes: ax.set_facecolor("white")
for ax, field, title in [(axes[0],"branch","Revenue by branch"),(axes[1],"product","Revenue by product")]:
    values = df.groupby(field).revenue.sum().sort_values()/1e6
    highlight = values.idxmax() if field=="branch" else None
    ax.barh(values.index,values.values,color=[RED if (x==highlight or (field=="product" and x in ["Laptop","Tablet"])) else GREY for x in values.index])
    ax.set_title(title,loc="left",weight="bold",fontsize=14)
    ax.set_xlabel("KES millions")
    ax.grid(axis="x",alpha=.18)
fig.text(.03,.015,"Source: Duka Electronics sales dataset | Colours: #8E0000 and #0BA184",color="#666",fontsize=8)
fig.tight_layout(rect=[0,0.04,1,1])
fig.savefig(FIG/"dashboard_2.png",dpi=170,bbox_inches="tight")
plt.close(fig)

records = df.assign(order_date=df.order_date.dt.strftime("%Y-%m-%d")).to_dict(orient="records")
html = """<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Duka Electronics Sales Dashboard</title><script src="https://cdn.plot.ly/plotly-2.35.2.min.js"></script><style>:root{--red:#8E0000;--green:#0BA184}body{font:16px Arial;background:#f5f6f8;color:#222;max-width:1200px;margin:auto;padding:24px}section{background:white;padding:18px;margin:14px 0;border-radius:12px}.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.value{font-size:26px;color:var(--red);font-weight:bold}label{margin-right:18px}h2{font-size:18px}@media(max-width:700px){.cards{grid-template-columns:1fr}}</style></head><body><h1>Duka Electronics | H1 2026 sales</h1><section><label>From <input type="date" id="start" value="2026-01-01"></label><label>To <input type="date" id="end" value="2026-06-29"></label><label>Channel <select id="channel"><option>All</option><option>In-store</option><option>Online</option><option>Phone order</option></select></label></section><div class="cards"><section>Total revenue<div class="value" id="rev"></div></section><section>Distinct orders<div class="value" id="orders"></div></section><section>Average order value<div class="value" id="aov"></div></section></div><section><h2>Monthly revenue trend</h2><div id="trend"></div></section><div class="cards"><section><h2>Revenue by branch</h2><div id="branch"></div></section><section><h2>Revenue by product</h2><div id="product"></div></section></div><p>Source: Duka Electronics sales data, 1 January–29 June 2026. Revenue = quantity × unit price. Colours: #8E0000 and #0BA184.</p><script>const rows=__DATA__,red="#8E0000",grey="#bbb";const fmt=n=>"KES "+Math.round(n).toLocaleString("en-KE");function draw(){let s=start.value,e=end.value,c=channel.value,d=rows.filter(r=>r.order_date>=s&&r.order_date<=e&&(c==="All"||r.channel===c)),rev=d.reduce((a,r)=>a+r.revenue,0),o=new Set(d.map(r=>r.order_id)).size;document.getElementById("rev").textContent=fmt(rev);document.getElementById("orders").textContent=o;document.getElementById("aov").textContent=fmt(o?rev/o:0);let m={};d.forEach(r=>{let k=r.order_date.slice(0,7);m[k]=(m[k]||0)+r.revenue});let keys=Object.keys(m).sort();Plotly.react("trend",[{x:keys.map(k=>k.slice(5)),y:keys.map(k=>m[k]/1e6),type:"scatter",mode:"lines+markers",line:{color:red,width:3}}],{yaxis:{title:"KES millions"},margin:{t:10}});[["branch","branch"],["product","product"]].forEach(([f,id])=>{let a={};d.forEach(r=>a[r[f]]=(a[r[f]]||0)+r.revenue);let names=Object.keys(a).sort((x,y)=>a[x]-a[y]);Plotly.react(id,[{x:names.map(n=>a[n]/1e6),y:names,type:"bar",orientation:"h",marker:{color:names.map(n=>f==="product"&&["Laptop","Tablet"].includes(n)?red:(f==="branch"&&a[n]===Math.max(...Object.values(a))?red:grey))}}],{xaxis:{title:"KES millions"},margin:{l:85,t:10}})}});}[start,end,channel].forEach(x=>x.addEventListener("change",draw));draw();</script></body></html>""".replace("__DATA__", json.dumps(records,separators=(",",":")))
(ROOT/"dashboard.html").write_text(html,encoding="utf-8")
print(f"Dashboard built: {len(df)} rows, KES {revenue:,.0f} revenue, {orders} orders, AOV KES {aov:,.0f}")
