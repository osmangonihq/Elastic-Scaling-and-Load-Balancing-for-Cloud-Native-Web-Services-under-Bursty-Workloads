# coding=utf-8
"""Redraw the paper figures using visual conventions from OSDI/EuroSys/NSDI papers."""
import csv, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(HERE, "figures")
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9,
    "axes.titlesize": 10, "axes.labelsize": 9,
    "legend.fontsize": 8, "xtick.labelsize": 8, "ytick.labelsize": 8,
    "axes.grid": True, "grid.alpha": 0.25, "grid.linewidth": 0.6,
    "figure.dpi": 180,
})
BLUE, ORANGE, GREEN, RED, GREY = "#2B6B9C", "#D97706", "#2E8B57", "#C0392B", "#5A6570"
POL = {"static": RED, "reactive": BLUE, "predictive": GREEN}

rows = list(csv.DictReader(open(os.path.join(HERE, "final_report_results.csv"))))
summary = {}
for r in rows:
    summary.setdefault((r["experiment"], r["configuration"]), []).append(r)
def avg(exp, cfg, field):
    return float(np.mean([float(r[field]) for r in summary[(exp, cfg)]]))
def std(exp, cfg, field):
    return float(np.std([float(r[field]) for r in summary[(exp, cfg)]]))

# ---------------------------------------------------------------- 1. architecture
def architecture():
    fig = plt.figure(figsize=(12.6, 8.4))
    axA = fig.add_axes([0.03, 0.40, 0.94, 0.56])
    axB = fig.add_axes([0.03, 0.03, 0.47, 0.32])
    axC = fig.add_axes([0.54, 0.03, 0.43, 0.32])
    for ax in (axA, axB, axC): ax.axis("off")

    def bx(ax, x, y, w, h, text, fc, ec, fs=8.0):
        ax.add_patch(FancyBboxPatch((x,y), w, h, boxstyle="round,pad=0.012,rounding_size=0.035",
                     fc=fc, ec=ec, lw=1.2, zorder=2))
        ax.text(x+w/2, y+h/2, text, ha="center", va="center", fontsize=fs, zorder=3, linespacing=1.3)
    def ar(ax, x1,y1,x2,y2, color, dashed=False, label=None, rad=0, scale=12):
        a=FancyArrowPatch((x1,y1),(x2,y2), arrowstyle="-|>", mutation_scale=scale, lw=1.5,
            color=color, linestyle=(0,(4,3)) if dashed else "-", zorder=4,
            connectionstyle="arc3,rad=%s"%rad)
        ax.add_patch(a)
        if label:
            ax.text((x1+x2)/2, (y1+y2)/2+0.16, label, ha="center", fontsize=7, color=color, zorder=5)
    def circ(ax, n, x, y, color):
        ax.add_patch(plt.Circle((x,y),0.15,fc=color,ec="white",lw=1,zorder=5))
        ax.text(x,y,str(n),ha="center",va="center",fontsize=8,color="white",weight="bold",zorder=6)

    # ---------------- (a) component architecture ----------------
    axA.set_xlim(0,16); axA.set_ylim(0,8)
    axA.text(0.02, 7.75, "(a) Component architecture and feedback paths", fontsize=10.5, weight="bold")
    axA.add_patch(FancyBboxPatch((0.1,0.4),15.8,6.9,boxstyle="round,pad=0.02,rounding_size=0.04",
                 fc="#f8fbfe",ec="#bbc9d6",lw=1,zorder=0))
    axA.add_patch(FancyBboxPatch((0.25,4.0),15.5,3.0,boxstyle="round,pad=0.015,rounding_size=0.04",
                 fc="#eef4fa",ec=BLUE,lw=1,zorder=1))
    axA.add_patch(FancyBboxPatch((0.25,0.65),15.5,3.05,boxstyle="round,pad=0.015,rounding_size=0.04",
                 fc="#fdf7e9",ec=ORANGE,lw=1,zorder=1))
    axA.text(0.45,6.72,"DATA PLANE",fontsize=9,weight="bold",color=BLUE)
    axA.text(0.45,3.42,"CONTROL PLANE",fontsize=9,weight="bold",color=ORANGE)
    bx(axA,0.4,4.55,2.6,1.5,"Clients / workload\nPoisson λ(t), burst 8→32 req/s\nseed 11..55","#ffffff",BLUE,7.8)
    bx(axA,3.6,4.55,2.9,1.5,"Ingress / Load balancer\nRR · least-connections · random\nper-replica backlog","#dce9f5",BLUE,7.8)
    bx(axA,7.1,4.35,4.4,1.9,"Deployment / ReplicaSet: N(t)∈[1,12]\nPod i = FIFO queue + CPU server (μ = 1)\nstates: starting (d = 15 s) / ready","#dce9f5",BLUE,7.8)
    bx(axA,12.15,4.55,3.4,1.5,"SLA monitor\nR_i = W_i + S_i\nviolation if R_i > 0.5 s","#ffffff",BLUE,7.8)
    for x1,x2 in [(3.0,3.6),(6.5,7.1),(11.5,12.15)]:
        ar(axA,x1,5.3,x2,5.3,BLUE)
    steps=[(0.4,"Measure\nmetrics m = 10 s\nutilisation, backlog, R_i"),
           (3.35,"Forecast\nλ̂(t+m) = λ(t)+m·s\n3-point trend"),
           (6.3,"Decide\nN* = clip(ceil(λ̂E[S]/ρ*),1,12)\nthresholds 0.7 / 0.3"),
           (9.25,"Act / HPA\nscale out / in\ncooldown τ = 20 s"),
           (12.2,"Observe\nSLA vs cost\ntune headroom ρ*")]
    for i,(x,txt) in enumerate(steps,1):
        bx(axA,x,0.95,2.6,1.75,txt,"#fff3d6",ORANGE,7.4)
        circ(axA,i,x+0.15,2.7,ORANGE)
    for x in [3.0,5.95,8.9,11.85]: ar(axA,x,1.85,x+0.35,1.85,ORANGE)
    ar(axA,13.9,4.55,13.2,2.7,GREEN,dashed=True,label="telemetry")
    ar(axA,9.7,2.7,9.5,4.35,RED,dashed=True,label="scale action",rad=-0.06)
    axA.text(8,0.35,"Solid: request path. Dashed green: telemetry. Dashed red: control action.",
             ha="center",fontsize=7.5,color=GREY)

    # ---------------- (b) closed-loop control view ----------------
    axB.set_xlim(0,10); axB.set_ylim(0,6)
    axB.text(0.05,5.75,"(b) Closed-loop control view",fontsize=10,weight="bold")
    bx(axB,0.2,3.4,1.7,1.0,"Reference\nρ*, R_SLA","#eef4fa",BLUE,7.5)
    bx(axB,2.5,3.4,1.5,1.0,"Σ error\ne = r − y","#ffffff",BLUE,7.5)
    bx(axB,4.6,3.4,2.0,1.0,"Controller\nforecast + clip","#fff3d6",ORANGE,7.5)
    bx(axB,7.2,3.4,1.6,1.0,"Actuator\nΔN, τ, d","#fff3d6",ORANGE,7.5)
    bx(axB,4.6,1.2,2.0,1.0,"Plant\nM/G/k queues","#eef4fa",BLUE,7.5)
    bx(axB,7.2,1.2,1.6,1.0,"Sensors\nsample m","#ffffff",BLUE,7.5)
    ar(axB,1.9,3.9,2.5,3.9,BLUE,label="r")
    ar(axB,4.0,3.9,4.6,3.9,BLUE,label="e")
    ar(axB,6.6,3.9,7.2,3.9,ORANGE,label="ΔN")
    ar(axB,8.0,3.4,8.0,2.2,ORANGE,label="N(t)")
    ar(axB,7.2,1.7,6.6,1.7,BLUE,label="y = (R, U)",rad=0)
    ar(axB,4.6,1.7,3.3,1.7,BLUE,rad=0)
    ar(axB,2.6,1.7,2.6,3.4,GREEN,dashed=True,label="feedback")
    axB.text(5,0.35,"y: response time R and utilisation U; sampled every 10 s",ha="center",fontsize=7,color=GREY)

    # ---------------- (c) replica lifecycle ----------------
    axC.set_xlim(0,10); axC.set_ylim(0,6)
    axC.text(0.05,5.75,"(c) Replica lifecycle",fontsize=10,weight="bold")
    bx(axC,0.3,2.6,2.0,1.1,"STOPPED\nno replica","#f2f2f2",GREY,7.5)
    bx(axC,2.9,2.6,2.0,1.1,"STARTING\nd = 15 s","#fff3d6",ORANGE,7.5)
    bx(axC,5.5,2.6,2.0,1.1,"READY\nserving requests","#e2f0d9",GREEN,7.5)
    bx(axC,8.1,2.6,1.6,1.1,"DRAINING\nscale in","#fff3d6",ORANGE,7.5)
    ar(axC,2.3,3.15,2.9,3.15,ORANGE,label="scale out")
    ar(axC,4.9,3.15,5.5,3.15,GREEN,label="ready")
    ar(axC,7.5,3.15,8.1,3.15,ORANGE,label="scale in")
    ar(axC,8.9,2.6,8.9,1.4,RED,dashed=True,label="terminate")
    ar(axC,5.5,3.7,5.5,4.7,GREEN,dashed=True,label="cooldown τ = 20 s")
    axC.text(5,0.35,"Transitions are rate-limited by the cooldown to avoid flapping",ha="center",fontsize=7,color=GREY)

    fig.savefig(os.path.join(FIG,"fig1_architecture.png"),bbox_inches="tight",facecolor="white")
    plt.close(fig)

# ---------------------------------------------------------------- burst anatomy
def burst_anatomy():
    ts = np.arange(0, 600, 10)
    fig, axes = plt.subplots(3, 1, figsize=(8.2, 5.6), sharex=True)
    metrics = [(5, "Offered load (requests/s)"), (3, "Active replicas"), (1, "P95 response time (s)")]
    for ax, (idx, ylab) in zip(axes, metrics):
        for policy in ["static", "reactive", "predictive"]:
            s = simulate_series(policy)
            ax.plot(s[:,0], s[:,idx], lw=1.7, color=POL[policy], label=policy.title())
        ax.axvspan(120, 420, color=ORANGE, alpha=0.12, lw=0)
        ax.axvline(120, color=GREY, ls="--", lw=0.9)
        ax.axvline(180, color=GREY, ls=":", lw=0.9)
        if idx == 1:
            ax.axhline(0.5, color="black", ls="--", lw=1, label="SLO (0.5 s)")
            ax.set_ylim(0, 2.0)
        ax.set_ylabel(ylab)
        ax.legend(loc="upper left", ncol=4, frameon=False, fontsize=7)
    axes[-1].set_xlabel("Time (s)")
    axes[0].set_title("Burst anatomy: load, capacity and tail latency (seed 11)", weight="bold")
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "fig12_rt_timeseries.png"), bbox_inches="tight")
    plt.close(fig)

def simulate_series(policy):
    # read the precomputed time-series CSV
    out = []
    with open(os.path.join(HERE, "final_report_timeseries.csv")) as fh:
        for r in csv.DictReader(fh):
            if r["policy"] == policy:
                out.append([float(r["time_s"]), float(r["mean_rt"]), float(r["utilisation"]),
                            float(r["instances"]), float(r["sla_rate"]), float(r["arrival_rate"])])
    return np.array(out)

# ---------------------------------------------------------------- grouped bars E1
def grouped_bars():
    fields = [("mean_rt", "Mean response time (s)"), ("p95_rt", "P95 response time (s)")]
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.4))
    for ax, (f, ylab) in zip(axes, fields):
        vals = [avg("E1_scaling", p, f) for p in POL]
        errs = [std("E1_scaling", p, f) for p in POL]
        bars = ax.bar([p.title() for p in POL], vals, yerr=errs, capsize=4,
                      color=[POL[p] for p in POL], edgecolor="black", lw=0.5, width=0.6)
        ax.set_ylabel(ylab)
        for b, v in zip(bars, vals):
            ax.text(b.get_x()+b.get_width()/2, b.get_height()+max(errs)*0.12, "%.3g"%v,
                    ha="center", fontsize=8)
    fig.suptitle("Scaling policy comparison (E1, 4x burst, mean +/- std over 5 seeds)", weight="bold")
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "fig3_mean_rt.png")); plt.close(fig)

# ---------------------------------------------------------------- CDF with Better
def cdf_better():
    fig, ax = plt.subplots(figsize=(7.4, 3.8))
    # CDF approximated from the recorded 10 s window mean response times
    for p in ["static", "reactive", "predictive"]:
        s = simulate_series(p)
        x = np.sort(np.repeat(s[:,1], 10))
        ax.plot(x, np.arange(1,len(x)+1)/len(x), lw=1.8, color=POL[p], label=p.title())
    ax.axvline(0.5, color="black", ls="--", lw=1, label="SLO = 0.5 s")
    ax.set_xlim(0, 2.5); ax.set_xlabel("Response time (s)"); ax.set_ylabel("Cumulative probability")
    ax.annotate("Better", xy=(0.1, 0.95), xytext=(0.75, 0.72), color=GREEN, weight="bold",
                arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.6))
    ax.legend(loc="lower right", frameon=False)
    ax.set_title("Response-time CDF with SLO threshold", weight="bold")
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "fig4_cdf.png")); plt.close(fig)

# ---------------------------------------------------------------- Pareto
def pareto():
    fig, ax = plt.subplots(figsize=(7.4, 4.2))
    points = []
    for p, label in [("static","Static"),("reactive","Reactive"),("predictive","Predictive")]:
        x = avg("E1_scaling", p, "cost"); y = avg("E1_scaling", p, "p95_rt")
        points.append((x,y,label)); ax.scatter(x,y,s=150,color=POL[p],edgecolor="black",zorder=4)
        ax.annotate("%s (%.3f s)"%(label,y),(x,y),textcoords="offset points",xytext=(7,7),fontsize=8)
    for rho in [0.5,0.6,0.8,0.9]:
        cfg="rho_%.2f"%rho
        x=avg("E7_headroom",cfg,"cost"); y=avg("E7_headroom",cfg,"p95_rt")
        ax.scatter(x,y,s=70,marker="s",color=GREEN,alpha=0.8,edgecolor="black",zorder=4)
        off=(5,8) if rho in (0.5,0.9) else (5,-13)
        ax.annotate("rho*=%.1f (%.2f s)"%(rho,y),(x,y),textcoords="offset points",xytext=off,fontsize=7.5)
    ax.axhline(0.5,color="black",ls="--",lw=1,label="SLO = 0.5 s")
    ax.annotate("Better", xy=(0.098, 0.45), xytext=(0.101, 1.6), color=GREEN, weight="bold", fontsize=9,
                arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.8))
    ax.set_yscale("log"); ax.set_ylim(0.35, 250)
    ax.set_xlabel("Cost (USD per 10 min)"); ax.set_ylabel("P95 response time (s, log scale)")
    ax.set_title("Cost-SLA trade-off: named policies and headroom targets", weight="bold")
    ax.legend(loc="upper right", frameon=False)
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "fig17_pareto.png")); plt.close(fig)

# ---------------------------------------------------------------- heatmap E9
def heatmap():
    bursts=[1,2,3,4]; rhos=[0.5,0.6,0.7,0.8,0.9]
    mat=np.zeros((len(rhos),len(bursts)))
    for i,rho in enumerate(rhos):
        for j,b in enumerate(bursts):
            cfg="b%d_r%.2f"%(b,rho)
            mat[i,j]=avg("E9_surface",cfg,"sla_violation")*100
    fig,ax=plt.subplots(figsize=(7.0,4.0))
    im=ax.imshow(mat,cmap="YlOrRd",aspect="auto",origin="lower")
    ax.set_xticks(range(len(bursts))); ax.set_xticklabels(["%dx"%b for b in bursts])
    ax.set_yticks(range(len(rhos))); ax.set_yticklabels(["%.1f"%r for r in rhos])
    ax.set_xlabel("Burst intensity"); ax.set_ylabel("Headroom target rho*")
    for i in range(len(rhos)):
        for j in range(len(bursts)):
            ax.text(j,i,"%.1f%%"%mat[i,j],ha="center",va="center",fontsize=8)
    fig.colorbar(im,ax=ax,label="SLA violation rate (%)")
    ax.set_title("Sensitivity surface: burst intensity x headroom target", weight="bold")
    fig.tight_layout(); fig.savefig(os.path.join(FIG,"fig_heatmap.png")); plt.close(fig)

# ---------------------------------------------------------------- LB bars
def lb_bars():
    lbs=["round_robin","least_connections","random"]
    vals=[avg("E2_load_balancing",l,"p95_rt") for l in lbs]
    errs=[std("E2_load_balancing",l,"p95_rt") for l in lbs]
    fig,ax=plt.subplots(figsize=(6.6,3.4))
    bars=ax.bar([l.replace("_"," ").title() for l in lbs],vals,yerr=errs,capsize=4,
                color=[BLUE,GREEN,ORANGE],edgecolor="black",lw=0.5,width=0.55)
    ax.set_ylabel("P95 response time (s)")
    for b,v in zip(bars,vals): ax.text(b.get_x()+b.get_width()/2,b.get_height()+max(errs)*0.12,"%.3f"%v,ha="center",fontsize=8)
    ax.set_title("Load-balancer comparison (E2, 2x burst)",weight="bold")
    fig.tight_layout(); fig.savefig(os.path.join(FIG,"fig6_lb.png")); plt.close(fig)

# ---------------------------------------------------------------- headroom + forecast
def headroom():
    rhos=[0.5,0.6,0.7,0.8,0.9]
    sla=[avg("E7_headroom","rho_%.2f"%r,"sla_violation")*100 for r in rhos]
    cost=[avg("E7_headroom","rho_%.2f"%r,"cost") for r in rhos]
    fig,ax1=plt.subplots(figsize=(7.0,3.6))
    ax1.plot(rhos,sla,marker="o",lw=2,color=RED,label="SLA violations (%)")
    ax1.set_xlabel("Headroom target rho*"); ax1.set_ylabel("SLA violations (%)",color=RED)
    ax2=ax1.twinx(); ax2.plot(rhos,cost,marker="s",lw=2,color=BLUE,label="Cost (USD / 10 min)")
    ax2.set_ylabel("Cost (USD / 10 min)",color=BLUE)
    ax1.set_title("Headroom target: violation rate versus cost (E7)",weight="bold")
    fig.tight_layout(); fig.savefig(os.path.join(FIG,"fig32_headroom.png")); plt.close(fig)

def forecast():
    cfgs=["naive","trend"]
    vals=[avg("E8_forecast",c,"sla_violation")*100 for c in cfgs]
    errs=[std("E8_forecast",c,"sla_violation")*100 for c in cfgs]
    fig,ax=plt.subplots(figsize=(5.8,3.2))
    bars=ax.bar(["Naive\npersistence","Linear\ntrend"],vals,yerr=errs,capsize=4,
                color=[ORANGE,GREEN],edgecolor="black",lw=0.5,width=0.5)
    for b,v in zip(bars,vals): ax.text(b.get_x()+b.get_width()/2,b.get_height()+max(errs)*0.12,"%.1f%%"%v,ha="center",fontsize=8)
    ax.set_ylabel("SLA violation rate (%)"); ax.set_title("Forecast ablation (E8)",weight="bold")
    fig.tight_layout(); fig.savefig(os.path.join(FIG,"fig33_forecast.png")); plt.close(fig)

def parameter_panels():
    specs = [
        ("E4: monitoring interval (s)", [5,10,20],
         [avg("E4_monitor","monitor_%ds"%m,"mean_rt") for m in [5,10,20]],
         "Mean response time (s)", BLUE, 10),
        ("E5: instance startup delay (s)", [5,15,30],
         [avg("E5_startup","startup_%ds"%d,"mean_rt") for d in [5,15,30]],
         "Mean response time (s)", ORANGE, 15),
        ("E6: service-time variability (sigma)", [0.20,0.35,0.50],
         [avg("E6_variability","sigma_%.2f"%v,"p95_rt") for v in [0.20,0.35,0.50]],
         "P95 response time (s)", GREEN, 0.35),
    ]
    fig, axes = plt.subplots(3,1,figsize=(7.4,8.0))
    for ax,(title,xs,ys,ylabel,color,default) in zip(axes,specs):
        ax.plot(xs,ys,marker="o",lw=2,color=color)
        ax.axvline(default,color=GREY,ls="--",lw=1)
        ax.set_title(title, fontsize=9.5, weight="bold")
        ax.set_ylabel(ylabel)
        for x,y in zip(xs,ys):
            ax.annotate("%.3g"%y,(x,y),textcoords="offset points",xytext=(5,5),fontsize=8)
    axes[-1].set_xlabel("Parameter value")
    fig.suptitle("Controller parameter sensitivity (E4-E6)", weight="bold", fontsize=11)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG,"fig_param_panels.png"), bbox_inches="tight")
    plt.close(fig)

architecture(); burst_anatomy(); grouped_bars(); cdf_better(); pareto(); heatmap()
lb_bars(); headroom(); forecast(); parameter_panels()
print("Redrew top-tier figures in", FIG)
