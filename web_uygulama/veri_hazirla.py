import json, numpy as np, pandas as pd, umap, warnings
from sklearn.preprocessing import normalize
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score as ARI, normalized_mutual_info_score as NMI
warnings.filterwarnings('ignore')
P='/home/user/serengeti_kumeleme'; O='/tmp/claude-0/s/334299188017/scratchpad/webapp/site/'
orn=pd.read_csv(f'{P}/ciktilar/orneklem.csv')
cats=sorted(orn.tur.unique()); y=orn.tur.map({c:i for i,c in enumerate(cats)}).values
TR={'elephant':'fil','giraffe':'zürafa','zebra':'zebra','wildebeest':'gnu','buffalo':'manda','warthog':'yaban domuzu',
'gazelleThomsons':'Thomson ceylanı','gazelleGrants':'Grant ceylanı','lionFemale':'dişi aslan','hyenaSpotted':'benekli sırtlan','ostrich':'devekuşu','baboon':'babun'}
d={'tur':[TR[c] for c in cats],'y':y.tolist(),'gece':orn.gece.astype(int).tolist(),'kiz':orn.kizilotesi.astype(int).tolist(),
   'saat':orn.saat.tolist(),'site':orn.site.tolist(),'sezon':orn.season.tolist(),'emb':{}}
for m in ['resnet50','vit_b16']:
  for g in ['tam','kirp']:
    X=normalize(np.load(f'{P}/ciktilar/gomme_{m}_{g}.npy'))
    pca=PCA(32,random_state=42).fit(X); Z=pca.transform(X)
    U=umap.UMAP(n_components=2,n_neighbors=15,min_dist=0.1,metric='cosine',random_state=42).fit_transform(X)
    U=(U-U.min(0))/(U.max(0)-U.min(0))
    l_full=KMeans(12,n_init=10,random_state=42).fit_predict(X)
    l_pca=KMeans(12,n_init=10,random_state=42).fit_predict(Z)
    d['emb'][f'{m}_{g}']={'pca':np.round(Z,3).ravel().tolist(),'umap':np.round(U,3).ravel().tolist(),
        'var':round(float(pca.explained_variance_ratio_.sum()),3)}
    print(m,g,'tam boyut ARI',round(ARI(y,l_full),4),'PCA32 ARI',round(ARI(y,l_pca),4),'NMI',round(NMI(y,l_pca),4),'var',round(pca.explained_variance_ratio_.sum(),3))
s=pd.read_csv(f'{P}/ciktilar/sonuc_algoritmalar.csv')
d['sonuc']=[{'e':f'{r.model}_{r.girdi}','a':r.algoritma,'ari':round(r.ARI,3),'nmi':round(r.NMI,3),'k':int(r.kume_sayisi)} for r in s.itertuples()]
json.dump(d,open(O+'data.json','w'),ensure_ascii=False,separators=(',',':'))
print('yazıldı')
