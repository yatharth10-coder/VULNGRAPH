"""Synthetic defensive exposure graph; no scanning or external connections."""
import networkx as nx
import numpy as np
import pandas as pd

def scenario(seed=42, size=24, density=.12):
    rng=np.random.default_rng(seed)
    g=nx.DiGraph()
    for i in range(size):
        zone=min(3, i*4//size)
        g.add_node(i, zone=zone, exposure=float(rng.uniform(.1,.85)), impact=float(rng.uniform(1,5) if zone<3 else rng.uniform(6,10)))
    for i in range(size):
        for j in range(i+1,size):
            if g.nodes[j]['zone']-g.nodes[i]['zone']<=1 and (j==i+1 or rng.random()<density):
                g.add_edge(i,j, weight=float(rng.uniform(.25,.9)))
    return g

def evaluate(g, patched=(), trials=1500, seed=123):
    """Independent edge activation model; common random numbers across policies."""
    rng=np.random.default_rng(seed); patched=set(patched)
    n=len(g); reached=np.zeros((trials,n),dtype=bool)
    sources=[i for i,d in g.nodes(data=True) if d['zone']==0]
    for i in sources:
        reached[:,i]=rng.random(trials)<g.nodes[i]['exposure']*(.1 if i in patched else 1)
    draws={e:rng.random(trials) for e in g.edges}
    for i in nx.topological_sort(g):
        for j in g.successors(i):
            p=g[i][j]['weight']*g.nodes[j]['exposure']*(.1 if j in patched else 1)
            reached[:,j]|=reached[:,i] & (draws[i,j]<p)
    critical=[i for i,d in g.nodes(data=True) if d['zone']==3]
    loss=reached[:,critical]@np.array([g.nodes[i]['impact'] for i in critical])
    return float(loss.mean()),float(loss.std(ddof=1)/np.sqrt(trials)),reached.mean(axis=0)

def policies(g,budget,seed=42):
    nodes=list(g); rng=np.random.default_rng(seed)
    central=nx.betweenness_centrality(g)
    return {'Random':list(rng.permutation(nodes))[:budget], 'Exposure':sorted(nodes,key=lambda i:g.nodes[i]['exposure'],reverse=True)[:budget], 'Centrality':sorted(nodes,key=central.get,reverse=True)[:budget], 'Exposure × impact':sorted(nodes,key=lambda i:g.nodes[i]['exposure']*g.nodes[i]['impact'],reverse=True)[:budget]}

def greedy(g,budget):
    chosen=[]
    for _ in range(budget):
        chosen.append(min((i for i in g if i not in chosen),key=lambda i:evaluate(g,chosen+[i],trials=400,seed=991)[0]))
    return chosen

def benchmark():
    rows=[]
    for seed in [42,43,44,45,46]:
        for density in [.08,.18]:
            g=scenario(seed,24,density); base=evaluate(g)[0]
            for budget in [1,3,5]:
                p=policies(g,budget,seed); p['Greedy risk']=greedy(g,budget)
                for name,chosen in p.items():
                    risk,se,_=evaluate(g,chosen)
                    rows.append(dict(seed=seed,density=density,budget=budget,method=name,baseline=base,risk=risk,mc_se=se,reduction=100*(base-risk)/base if base else 0))
    return pd.DataFrame(rows)
if __name__=='__main__':
    from pathlib import Path
    Path('results').mkdir(exist_ok=True); benchmark().to_csv('results/benchmark.csv',index=False)
