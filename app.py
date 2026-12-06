from pathlib import Path
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import networkx as nx
from engine import scenario,evaluate,policies,greedy
st.set_page_config(page_title='VULNGRAPH',layout='wide')
st.title('VULNGRAPH | Cyber Risk Research Lab')
st.caption('Synthetic exposure graphs • Defensive remediation • Offline Monte Carlo simulation')
seed=st.sidebar.selectbox('Scenario seed',[42,43,44,45,46]); density=st.sidebar.selectbox('Connectivity',[.08,.18]); budget=st.sidebar.slider('Patch budget (assets)',1,5,3)
@st.cache_data
def run(seed,density,budget):
    g=scenario(seed,24,density); base,se,prob=evaluate(g); p=policies(g,budget,seed); p['Greedy risk']=greedy(g,budget)
    rows=[]
    for name,chosen in p.items():
        risk,err,_=evaluate(g,chosen); rows.append(dict(method=name,risk=risk,mc_se=err,reduction=100*(base-risk)/base if base else 0,assets=', '.join(map(str,chosen))))
    return g,base,se,prob,p,pd.DataFrame(rows)
g,base,se,prob,p,df=run(seed,density,budget)
a,b,c=st.columns(3); a.metric('Assets',len(g)); b.metric('Exposure links',g.number_of_edges()); c.metric('Baseline expected impact',f'{base:.3f}')
tabs=st.tabs(['Risk overview','Network graph','Remediation','Multi-scenario benchmark','Methodology'])
with tabs[0]:
    st.subheader('Which assets should defenders remediate under a limited budget?')
    st.plotly_chart(px.bar(df,x='method',y='risk',error_y='mc_se',title='Residual expected critical-asset impact (lower is better)'),use_container_width=True)
    st.dataframe(pd.DataFrame([dict(asset=i,zone=d['zone'],exposure=d['exposure'],impact=d['impact'],reach_probability=prob[i]) for i,d in g.nodes(data=True)]),use_container_width=True)
with tabs[1]:
    method=st.selectbox('Highlight remediation policy',list(p)); pos=nx.multipartite_layout(g,subset_key='zone'); x=[];y=[]
    for i,j in g.edges:
        x.extend([pos[i][0],pos[j][0],None]); y.extend([pos[i][1],pos[j][1],None])
    fig=go.Figure(go.Scatter(x=x,y=y,mode='lines',line=dict(color='gray',width=1),hoverinfo='skip'))
    fig.add_trace(go.Scatter(x=[pos[i][0] for i in g],y=[pos[i][1] for i in g],mode='markers+text',text=[str(i) for i in g],textposition='top center',marker=dict(size=16,color=['green' if i in p[method] else 'orange' if g.nodes[i]['zone']==3 else 'steelblue' for i in g])))
    fig.update_layout(showlegend=False,xaxis=dict(visible=False),yaxis=dict(visible=False)); st.plotly_chart(fig,use_container_width=True); st.caption('Green: selected remediation; orange: critical assets; blue: other assets. Links run from lower to higher asset IDs.')
with tabs[2]:
    st.dataframe(df,use_container_width=True); st.plotly_chart(px.bar(df,x='method',y='reduction',title='Expected impact reduction (%)'),use_container_width=True); st.download_button('Download scenario CSV',df.to_csv(index=False),'scenario.csv')
with tabs[3]:
    path=Path(__file__).parent/'results'/'benchmark.csv'
    if path.exists():
        data=pd.read_csv(path); summary=data.groupby(['budget','method'],as_index=False).reduction.agg(['mean','std']).reset_index(); st.plotly_chart(px.line(summary,x='budget',y='mean',color='method',error_y='std',markers=True),use_container_width=True); st.dataframe(summary); st.download_button('Download benchmark CSV',data.to_csv(index=False),'benchmark.csv')
    else: st.info('Run python engine.py to generate benchmark.')
with tabs[4]:
    st.markdown('''**Model:** directed acyclic synthetic graphs, four zones, independent stochastic exposure transitions. Entry assets activate probabilistically; reachable assets propagate exposure. Remediation reduces an asset’s activation probability by 90% (assumed). Risk is the expected sum of impacted critical assets.\n\n**Evaluation:** 1,500 Monte Carlo trials per policy with shared random draws; greedy selection uses a separate 400-trial sample. Five topology seeds, two densities and three budgets. Error bars are Monte Carlo standard errors or descriptive between-scenario SD, not real-world uncertainty.\n\n**Limitations:** no CVE feeds, live scans, real exploit probabilities, validated financial loss, or real network telemetry. Equal patch costs, independent transitions, synthetic DAGs and fixed mitigation effectiveness are simplifying assumptions. Greedy is not guaranteed optimal.''')
