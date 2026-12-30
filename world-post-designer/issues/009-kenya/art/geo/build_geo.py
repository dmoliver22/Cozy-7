"""Issue 009: ready-made GeoJSON for the Kenya wall map, from Natural Earth 1:10m (PD) and GeoNames (CC BY 4.0).
Args: KE.txt outdir   (run with python3 -P)"""
import sys,json,math
sys.path.insert(0,'/tmp/claude-0/s/504754327388/scratchpad/issue009/scripts')
from I_ne_ken import load
from I_geod import inv
import numpy as np
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
from skimage.measure import find_contours
from shapely.geometry import mapping,Polygon,LineString,box,MultiPolygon
from shapely.ops import unary_union
ke,out=sys.argv[1:3]
def dump(n,feats):
    json.dump({'type':'FeatureCollection','features':[{'type':'Feature','geometry':mapping(g),'properties':p} for g,p in feats]},open(f'{out}/{n}','w'))
    print(n,len(feats))
FR=box(30.5,-6.5,45.5,7)
C={r['ADMIN']:g.buffer(0) for r,g in load('ne_10m_admin_0_countries') if g.intersects(FR)}
K=C.pop('Kenya')
NE_L=[(33.9042,-1.0026),(33.8985,-0.7991),(33.8948,-0.6627),(33.9113,-0.5193),(33.9351,-0.3131),(33.9535,-0.1544)]
ORD=[(33.9333,-1.0026),(33.9333,-0.902),(33.92775,-0.56097),(33.93254,-0.45655),(33.9535,-0.1544)]
sl=Polygon(NE_L+ORD[::-1]).buffer(0)
K2=K.difference(sl.buffer(0.0006))
K2=max(K2.geoms,key=lambda g:g.area) if K2.geom_type=='MultiPolygon' and False else K2
print('Kenya share kept',K2.area/K.area,'sliver parts',K2.geom_type)
if K2.geom_type=='MultiPolygon': K2=MultiPolygon([p for p in K2.geoms if p.area>2e-6])
T=[g for r,g in load('ne_10m_admin_0_disputed_areas') if r['BRK_A3']=='B17'][0].buffer(0)
dump('kenya.geojson',[(K2,{'name':'Kenya, as administered, Ilemi Triangle (B17) included; lake border moved to the 1926 Order'})])
dump('ilemi.geojson',[(T,{'name':'Ilemi Triangle (Natural Earth B17)','note':'administered by Kenya, claimed by South Sudan'})])
dump('neighbours.geojson',[(g.intersection(FR),{'name':n}) for n,g in C.items()])
c=[p[:2] for p in (max(T.geoms,key=lambda g:g.area) if T.geom_type=='MultiPolygon' else T).exterior.coords]
south=[p for p in c if abs(p[1]-4.62)<0.012]
w,e=min(c),max(south) if south else max(c)
i,j=c.index(w),c.index(e)
def path(a,b): return c[a:b+1] if a<=b else c[a:]+c[1:b+1]
p1,p2=path(i,j),path(j,i)
lo,hi=(p1,p2[::-1]) if np.mean([p[1] for p in p1])<np.mean([p[1] for p in p2]) else (p2[::-1],p1)
print('ilemi west',w,'east',e,'south pts',len(lo),'lat',min(p[1] for p in lo),max(p[1] for p in lo),'| north pts',len(hi),'lat max',max(p[1] for p in hi))
S,A,Z=(41.55956,-1.66222),(41.7296667,-1.7941944),(44.5918611,-3.0725833)
# geodesic A-Z, 41 points (by bisection on Vincenty is overkill: chord interpolation error checked below)
geo=[(A[0]+(Z[0]-A[0])*t,A[1]+(Z[1]-A[1])*t) for t in np.linspace(0,1,41)]
az0=inv(A[1],A[0],Z[1],Z[0])[1]; m=geo[20]; d,az=inv(A[1],A[0],m[1],m[0]); print('mid-chord offset m',round(d*math.sin(math.radians(az-az0)),1))
lines=[(LineString(lo),{'kind':'dashed','name':'1914 line','note':'straight line, about 4.62 N; the line South Sudan claims'}),
 (LineString(hi),{'kind':'dashed','name':'1938 line [inference]','note':'northern edge of Natural Earth B17'}),
 (LineString([S,A]),{'kind':'dotted','name':'ICJ 2021, territorial sea','note':'straight stand-in for the median line; coordinates and azimuth agree with reports of the judgment of 12 October 2021, seen in search on 30 December 2026'}),
 (LineString(geo),{'kind':'dotted','name':'ICJ 2021, geodetic line azimuth 114','note':'coordinates and azimuth agree with reports of the judgment of 12 October 2021, seen in search on 30 December 2026'}),
 (LineString(ORD),{'kind':'solid','name':'Lake Victoria, 1926 Order','note':'through island points from GeoNames; good to about 1 km'})]
dump('lines.geojson',lines)
pts,h=[],[]
for l in open(ke,encoding='utf-8'):
    r=l.rstrip('\n').split('\t')
    if len(r)<17 or r[16] in('','-9999'): continue
    v=float(r[16])
    pts.append((float(r[5]),float(r[4])));h.append(v)
pts,h=np.array(pts),np.array(h)
x0,y0,x1,y1=K2.bounds;ST=0.025
xs=np.arange(x0-.2,x1+.2,ST);ys=np.arange(y0-.2,y1+.2,ST);gx,gy=np.meshgrid(xs,ys)
tree=cKDTree(pts);dist,idx=tree.query(np.c_[gx.ravel(),gy.ravel()],k=10)
wt=1/np.maximum(dist,0.004)**2
hh=np.clip(h[idx],np.median(h[idx],axis=1)[:,None]-900,np.median(h[idx],axis=1)[:,None]+900)
G=gaussian_filter(((wt*hh).sum(1)/wt.sum(1)).reshape(gx.shape),1.4)
pad=np.pad(G,1,constant_values=-1000);feats=[]
polys=lambda g:list(g.geoms) if hasattr(g,'geoms') else [g]
for ed in (200,500,1000,1500,2000,3000):
    ab=None;R=[]
    for q in find_contours(pad,ed):
        if len(q)<4: continue
        P=Polygon([(x0-.2+(b-1)*ST,y0-.2+(a-1)*ST) for a,b in q]).buffer(0)
        if P.area>0:R.append(P)
    for P in sorted(R,key=lambda P:-P.area): ab=P if ab is None else ab.symmetric_difference(P)
    ab=(ab or Polygon()).buffer(0).intersection(K2).simplify(0.005)
    ab=unary_union([Polygon(p.exterior,[r for r in p.interiors if Polygon(r).area>=.004]) for p in polys(ab) if p.geom_type=='Polygon' and p.area>=.004])
    feats.append((ab,{'above':ed}));print(ed,'share',round(ab.area/K2.area,3),'parts',len(polys(ab)))
dump('relief.geojson',feats)
for nm,la,lo_ in(('Nairobi',-1.28333,36.81667),('Mount Kenya',-.1525,37.3083),('Eldoret',.52,35.27),('Kisumu',-.10,34.76),('Lodwar',3.12,35.6),('Mombasa',-4.05,39.66),('Marsabit',2.33,37.99),('Garissa',-.45,39.65),('Elgon',1.12,34.52),('Magadi',-1.9,36.29)):
    print(nm,int(G[int(round((la-ys[0])/ST)),int(round((lo_-xs[0])/ST))]),end='; ')
