"""Regenerate teaching examples only. No repository experiment is executed."""
from pathlib import Path
import csv, json, math, platform
import numpy as np
import scipy
from scipy.stats import norm, t
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
def main():
    (ROOT/'figures').mkdir(exist_ok=True)
    (ROOT/'results').mkdir(exist_ok=True)
    mu, sigma, lsl, usl, subgroup = 100., 2., 0., 90., 25
    cp = (usl-lsl)/(6*sigma)
    cpk = min((usl-mu)/(3*sigma),(mu-lsl)/(3*sigma))
    limits = [mu-3*sigma/math.sqrt(subgroup), mu+3*sigma/math.sqrt(subgroup)]
    # Fixed illustrative mean series; not a random sample or a stability test.
    means = mu+np.array([.1,-.2,.3,-.1,.4,-.3,.2,.0,-.4,.2,.1,-.1,.3,-.2,.0,.2,-.3,.1,-.1,.3])
    d = np.array([1]*20+[-1]*10+[0]*170,dtype=float)
    effect = float(d.mean()); se = float(d.std(ddof=1)/math.sqrt(len(d)))
    interval = [effect-t.ppf(.975,199)*se, effect+t.ppf(.975,199)*se]
    zero_bound = 1-.05**(1/300)
    # Exact algebra and trusted-library numerical cross-checks.
    assert cp == 7.5 and math.isclose(cpk,-5/3)
    assert np.allclose(limits,[98.8,101.2])
    assert 1_000_000*12/3000 == 4000
    assert 1_000_000*10/1000 == 10000
    assert math.isclose((1-zero_bound)**300,.05)
    assert np.allclose(interval,[-.00368671266937464,.10368671266937465])
    assert math.isclose(1-120/100,-.2)
    # Check elementary identities on synthetic arrays and correlated covariance.
    y=np.array([1.,2.,7.,10.]); target=4.
    assert np.isclose(np.mean((y-target)**2),(y.mean()-target)**2+y.var())
    n=10;rho=.7;cov=rho**np.abs(np.subtract.outer(np.arange(n),np.arange(n)))
    variance_formula=(1+2*sum((1-k/n)*rho**k for k in range(1,n)))/n
    assert np.isclose(cov.sum()/n**2,variance_formula)
    lam=.2;steps=12
    assert np.isclose(sum((lam*(1-lam)**j)**2 for j in range(steps)),lam/(2-lam)*(1-(1-lam)**(2*steps)))
    results={'scope':'SYNTHETIC teaching examples; not empirical case-study replication',
       'capability':{'Cp':cp,'Cpk':cpk,'mean_chart_limits_ms':limits,'normal_p_out':float(norm.cdf((lsl-mu)/sigma)+norm.sf((usl-mu)/sigma))},
       'defects':{'units':1000,'opportunities_per_unit':3,'failed_checks':12,'defective_units':10,'DPMO':4000,'defective_unit_rate':.01},
       'zero_failures':{'n':300,'one_sided_confidence':.95,'upper_bound':zero_bound},
       'paired_binary':{'n':200,'candidate_only':20,'baseline_only':10,'both_correct':150,'neither':20,'effect':effect,'t_approx_ci95':[float(x) for x in interval]},
       'cost':{'candidate':120,'reference':100,'A':1-120/100,'ratio':120/100},
       'identities':{'squared_loss':'PASS','autocorrelated_mean_variance':'PASS','EWMA_variance':'PASS'},
       'dependencies':{'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,'matplotlib':matplotlib.__version__}}
    (ROOT/'results/synthetic_results.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8')
    with (ROOT/'results/synthetic_mean_series.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['subgroup','illustrative_mean_ms']);w.writerows(enumerate(means,1))
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'savefig.dpi':220})
    navy='#18344d';teal='#007e87';red='#a93935';gold='#ad7b23'
    fig,ax=plt.subplots(1,2,figsize=(9,3.25),layout='constrained')
    ax[0].plot(np.arange(1,21),means,'o-',color=teal,lw=1.3,ms=3)
    for value in limits:ax[0].axhline(value,color=navy,ls='--',lw=1)
    ax[0].axhline(usl,color=red,lw=1.5,label='Upper specification: 90 ms')
    ax[0].set(xlabel='Subgroup (25 observations)',ylabel='Subgroup mean (ms)',title='A. Stable-model illustration',ylim=(88,103))
    ax[0].text(1,101.5,'Mean-chart UCL = 101.2',color=navy,fontsize=8)
    ax[0].text(1,97.7,'Mean-chart LCL = 98.8',color=navy,fontsize=8)
    ax[0].legend(loc='lower right',fontsize=7,frameon=False)
    xx=np.linspace(84,110,700);pdf=norm.pdf(xx,mu,sigma)
    ax[1].plot(xx,pdf,color=teal,lw=1.8);ax[1].fill_between(xx,pdf,where=xx>usl,color=red,alpha=.16)
    ax[1].axvline(usl,color=red,lw=1.5);ax[1].set(xlabel='Individual latency (ms)',ylabel='Density',title='B. Assumed individual distribution')
    ax[1].text(86,.17,'USL',color=red);ax[1].text(94,.035,'Cp = 7.5; Cpk = -1.667',fontsize=8)
    fig.savefig(ROOT/'figures/figure1_stability.png');fig.savefig(ROOT/'figures/figure1_stability.svg');plt.close(fig)
    fig,ax=plt.subplots(1,2,figsize=(9,3.2),layout='constrained')
    ax[0].errorbar([100*effect],[0],xerr=[[100*(effect-interval[0])],[100*(interval[1]-effect)]],fmt='o',color=navy,capsize=4)
    ax[0].axvline(0,color='gray',lw=.8);ax[0].axvline(2,color=gold,ls='--',label='Useful-effect threshold: 2 pp')
    ax[0].set(xlabel='Accuracy difference (percentage points)',yticks=[],ylim=(-1,1),title='A. Positive estimate; gate unresolved')
    ax[0].legend(loc='lower center',fontsize=7,frameon=False)
    bottom=np.zeros(2)
    for label,values,color in [('Execution',[70,60],teal),('Verification',[20,35],navy),('Maintenance',[10,25],gold)]:
        ax[1].bar(['Reference','Candidate'],values,bottom=bottom,label=label,color=color,width=.55);bottom+=values
    ax[1].set(ylabel='Illustrative lifecycle cost (units)',title='B. Matched-quality cost example',ylim=(0,153))
    ax[1].legend(loc='upper left',fontsize=7,frameon=False,ncol=1)
    ax[1].text(1,124,'120',ha='center');ax[1].text(0,104,'100',ha='center')
    fig.savefig(ROOT/'figures/figure2_gates.png');fig.savefig(ROOT/'figures/figure2_gates.svg');plt.close(fig)
    print(json.dumps(results,indent=2))
if __name__=='__main__':main()
