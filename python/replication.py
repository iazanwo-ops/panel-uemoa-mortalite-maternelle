"""Réplication Python des estimations du mémoire (équivalent des commandes Stata).
Usage : python python/replication.py (depuis la racine du dépôt)
Sorties : results/results.json et results/figures/*.png
"""
import pandas as pd, numpy as np, json, pathlib
ROOT=pathlib.Path(__file__).resolve().parent.parent
DATA=ROOT/'data'/'Data.xlsx'; OUT=ROOT/'results'; (OUT/'figures').mkdir(parents=True,exist_ok=True)
from scipy import stats
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt

d=pd.read_excel(DATA)
d['lh']=np.log(d.health_exp); d['lmmr']=np.log(d.mmr)
e=d.dropna().sort_values(['country','year']).reset_index(drop=True)
e['trend']=e.year-2005
cid=pd.factorize(e.country)[0]; G=7; n=len(e)
R={}
def fit(df,X,y='mmr',c=None):
    c=pd.factorize(df.country)[0] if c is None else c; G=c.max()+1
    Xw=(df[X]-df.groupby('country')[X].transform('mean')).values.astype(float)
    yw=(df[y]-df.groupby('country')[y].transform('mean')).values
    XXi=np.linalg.inv(Xw.T@Xw); b=XXi@Xw.T@yw; u=yw-Xw@b; N=len(df);k=len(X)
    S=sum(np.outer(Xw[c==g].T@u[c==g],Xw[c==g].T@u[c==g]) for g in range(G))
    V=XXi@S@XXi*G/(G-1)*(N-1)/(N-k)
    se=np.sqrt(np.diag(V)); r2=1-u@u/(yw@yw)
    return b,se,2*stats.t.sf(abs(b/se),G-1),r2,u,Xw,yw
def row(df,X,y='mmr',keep=2):
    b,se,p,r2,*_=fit(df,X,y); return dict(b=b[:keep].tolist(),se=se[:keep].tolist(),p=p[:keep].tolist(),r2=r2,n=len(df))
X=['lh','educ_fem']; R['fe_cl']=row(e,X)
b,se,p,r2,u,Xw,yw=fit(e,X); s2=u@u/(n-G-2); sec=np.sqrt(np.diag(s2*np.linalg.inv(Xw.T@Xw)))
R['fe_std']=dict(b=b.tolist(),se=sec.tolist(),p=(2*stats.t.sf(abs(b/sec),n-G-2)).tolist(),r2=r2,n=n)
def dk(L):
    h=pd.DataFrame(Xw*u[:,None]); h['t']=e.year.values; H=h.groupby('t').sum().sort_index().values; S=H.T@H
    for l in range(1,L+1):
        Gm=H[l:].T@H[:-l]; S+=(1-l/(L+1))*(Gm+Gm.T)
    XXi=np.linalg.inv(Xw.T@Xw); return XXi@S@XXi
Vd=dk(2); sed=np.sqrt(np.diag(Vd)); T=e.year.nunique()
R['fe_dk']=dict(b=b.tolist(),se=sed.tolist(),p=(2*stats.t.sf(abs(b/sed),T-1)).tolist(),r2=r2,n=n)
import statsmodels.api as sm
from linearmodels.panel import RandomEffects
p_=e.set_index(['country','year']); re=RandomEffects(p_.mmr,sm.add_constant(p_[X])).fit()
R['re']=dict(b=re.params[X].tolist(),se=re.std_errors[X].tolist(),p=re.pvalues[X].tolist(),n=n,theta=float(re.theta.iloc[0,0]))
Y=pd.get_dummies(e.year,prefix='y',drop_first=True,dtype=float); e2=pd.concat([e,Y],axis=1)
R['fe_year']=row(e2,X+list(Y.columns)); R['fe_trend']=row(e,X+['trend'])
e['per2']=(e.year>2010).astype(float); e['per3']=(e.year>2016).astype(float); R['fe_period']=row(e,X+['per2','per3'])
for c in e.country.unique(): e['tr_'+c]=(e.country==c)*e.trend
R['fe_ctrend']=row(e,X+['tr_'+c for c in e.country.unique()]); R['fe_logmmr']=row(e,X,'lmmr'); R['fe_logmmr_trend']=row(e,X+['trend'],'lmmr')
f=e.copy()
for v in ['mmr','lh','educ_fem']: f['d_'+v]=f.groupby('country')[v].diff()
f=f[(f.year-f.groupby('country').year.shift())==1].dropna(subset=['d_mmr']).reset_index(drop=True); c=pd.factorize(f.country)[0]
m=sm.OLS(f.d_mmr,sm.add_constant(f[['d_lh','d_educ_fem']])).fit(cov_type='cluster',cov_kwds={'groups':c})
R['fd']=dict(b=m.params[1:].tolist(),se=m.bse[1:].tolist(),p=(2*stats.t.sf(abs(m.params[1:]/m.bse[1:]),6)).tolist(),n=len(f))
rng=np.random.default_rng(20261211); webb=np.array([-np.sqrt(1.5),-1,-np.sqrt(.5),np.sqrt(.5),1,np.sqrt(1.5)])
def wcr(df,Xs,j,B=9999):
    cc=pd.factorize(df.country)[0]; Xr=[x for i,x in enumerate(Xs) if i!=j]
    Xrw=(df[Xr]-df.groupby('country')[Xr].transform('mean')).values.astype(float); ywv=(df.mmr-df.groupby('country').mmr.transform('mean')).values
    fit_=Xrw@np.linalg.lstsq(Xrw,ywv,rcond=None)[0]; ur=ywv-fit_; b0,s0,*_=fit(df,Xs); t0=b0[j]/s0[j]; d2=df.copy(); ts=[]
    for _ in range(B):
        w=rng.choice(webb,cc.max()+1)[cc]; d2['ys']=fit_+w*ur; bb,ss,*_=fit(d2,Xs,'ys'); ts.append(bb[j]/ss[j])
    return float(np.mean(np.abs(ts)>=abs(t0)))
R['wcr_educ']=wcr(e,X,1); R['wcr_lh']=wcr(e,X,0); R['wcr_educ_year']=wcr(e2,X+list(Y.columns),1,3999)
em=e.copy()
for v in X: em['m_'+v]=em.groupby('country')[v].transform('mean')
mo=sm.OLS(em.mmr,sm.add_constant(em[X+['m_lh','m_educ_fem']])).fit(cov_type='cluster',cov_kwds={'groups':cid})
Rm=np.zeros((2,5)); Rm[0,3]=1; Rm[1,4]=1; w=mo.wald_test(Rm,use_f=False,scalar=True)
R['mundlak']=dict(chi2=float(w.statistic),p=float(w.pvalue),F=float(w.statistic)/2,pF=float(stats.f.sf(w.statistic/2,2,6)))
lo={}
for cn in e.country.unique():
    s=e[e.country!=cn].reset_index(drop=True); b_,s_,p_,*_=fit(s,X); lo[cn]=dict(b=float(b_[1]),se=float(s_[1]),p=float(p_[1]),bl=float(b_[0]),pl=float(p_[0]))
R['loo']=lo
R['desc_full']=d[['mmr','health_exp','lh','educ_fem']].agg(['count','mean','std','min','max']).T.to_dict('index')
R['desc_est']=e[['mmr','health_exp','lh','educ_fem']].agg(['count','mean','std','min','max']).T.to_dict('index')
R['within_sd']={v:float((e[v]-e.groupby('country')[v].transform('mean')).std()) for v in ['mmr','health_exp','lh','educ_fem']}
R['between_sd_full']={v:float(d.groupby('country')[v].mean().std()) for v in ['mmr','health_exp','lh']}
R['by_country']=e.groupby('country').agg(n=('mmr','size'),y0=('year','min'),y1=('year','max'),mmr=('mmr','mean'),he=('health_exp','mean'),ed=('educ_fem','mean')).round(2).reset_index().to_dict('records')
R['corr_educ_year']={c_:float(np.corrcoef(g.educ_fem,g.year)[0,1]) for c_,g in e.groupby('country')}
json.dump(R,open(OUT/'results.json','w'),indent=1,default=float)
fig,ax=plt.subplots(1,2,figsize=(10,3.6))
for c_,g in e.groupby('country'):
    ax[0].plot(g.year,g.mmr,label=c_,lw=1.6); ax[1].plot(g.year,g.educ_fem,lw=1.6)
ax[0].set_title('Mortalité maternelle (/100 000)',fontsize=10); ax[1].set_title('Éducation des femmes (années)',fontsize=10)
for a in ax: a.spines[['top','right']].set_visible(False); a.set_xlabel('Année')
ax[0].legend(ncol=4,fontsize=7,frameon=False); plt.tight_layout(); plt.savefig(str(OUT/'figures'/'fig1_trajectoires.png'),dpi=200)
fig,a=plt.subplots(figsize=(6.5,3.4)); names=list(lo); vals=[lo[k]['b'] for k in names]; errs=[stats.t.ppf(.975,5)*lo[k]['se'] for k in names]
a.errorbar(vals,range(len(names)),xerr=errs,fmt='o',color='#1F3864',capsize=3); a.axvline(0,color='gray',lw=.8); a.axvline(R['fe_cl']['b'][1],color='#C00000',ls='--',lw=.8)
a.set_yticks(range(len(names))); a.set_yticklabels(['sans '+k for k in names],fontsize=8); a.set_xlabel("Coefficient de l'éducation (IC 95 %)",fontsize=9); a.spines[['top','right']].set_visible(False); plt.tight_layout(); plt.savefig(str(OUT/'figures'/'fig2_leave_one_out.png'),dpi=200)
y=d.groupby('year').agg(mmr=('mmr','mean'),h=('health_exp','mean'))
fig,ax=plt.subplots(1,2,figsize=(10,3.4)); ax[0].plot(y.index,y.mmr,color='#1F3864',lw=2); ax[0].set_title('MMR moyen, 8 pays UEMOA (/100 000)',fontsize=10); ax[1].plot(y.index,y.h,color='#548235',lw=2); ax[1].set_title('Dépenses de santé moyennes/hab. (USD PPA)',fontsize=10)
for a in ax: a.spines[['top','right']].set_visible(False); a.set_xlabel('Année')
plt.tight_layout(); plt.savefig(str(OUT/'figures'/'fig3_moyennes.png'),dpi=200)
specs=[('FE + cluster (référence)','fe_cl'),('FE + effets année','fe_year'),('FE + tendance commune','fe_trend'),('FE + 3 sous-périodes','fe_period'),('FE + tendances par pays','fe_ctrend'),('Différences premières','fd')]
fig,a=plt.subplots(figsize=(7,3.4))
for i,(l,k) in enumerate(specs[::-1]):
    bb=R[k]['b'][1]; ss=R[k]['se'][1]; t=stats.t.ppf(.975,6); a.errorbar(bb,i,xerr=t*ss,fmt='o',color='#C00000' if k=='fe_cl' else '#1F3864',capsize=3)
a.axvline(0,color='gray',lw=.8); a.set_yticks(range(len(specs))); a.set_yticklabels([s[0] for s in specs[::-1]],fontsize=8); a.set_xlabel("Coefficient de l'éducation (IC 95 %, t à 6 d.d.l.)",fontsize=9); a.spines[['top','right']].set_visible(False); plt.tight_layout(); plt.savefig(str(OUT/'figures'/'fig4_robustesse.png'),dpi=200)
