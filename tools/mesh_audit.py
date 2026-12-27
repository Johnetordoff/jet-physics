"""Read-only preflight of STL/3MF meshes and archive checksums. No printer I/O.
Topology gate only: no self-intersection, wall thickness, support or physical qualification.
"""
from pathlib import Path
from collections import Counter, defaultdict
from io import BytesIO
import hashlib, json, math, re, struct, sys, time, zipfile
import xml.etree.ElementTree as ET

TOPOLOGY_ERRORS = ('boundary_edges','nonmanifold_edges','winding_conflicts','degenerate_triangles',
                   'duplicate_triangles','nonmanifold_vertex_links','nonpositive_volume_components')

def sha(d): return hashlib.sha256(d).hexdigest()
def vsub(a,b):
    # Mesh vertices and local origins are three-coordinate tuples.
    return a[0]-b[0], a[1]-b[1], a[2]-b[2]
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def dot(a,b): return sum((a[0]*b[0], a[1]*b[1], a[2]*b[2]))
def mesh(tris,units):
    vs=[]; index={}; fs=[]; edges=defaultdict(list); dup=Counter(); bad=0; parent=[]
    def find(i):
        while i!=parent[i]:
            parent[i]=parent[parent[i]]; i=parent[i]
        return i
    def merge(i,j): parent[find(i)]=find(j)
    for tri in tris:
        if any(not math.isfinite(x) for p in tri for x in p): raise ValueError("nonfinite vertex")
        ids=[]
        for p in tri:
            key=tuple(round(x,6) for x in p)
            if key not in index: index[key]=len(vs); vs.append(key)
            ids.append(index[key])
        ia,ib,ic=ids
        a,b,c=vs[ia],vs[ib],vs[ic]
        normal=cross(vsub(b,a),vsub(c,a))
        if len(set(ids))!=3 or dot(normal,normal)<=1e-24:
            bad+=1; continue
        i=len(fs); fs.append(ids);parent.append(i); dup[tuple(sorted(ids))]+=1
        for a,b in zip(ids,ids[1:]+ids[:1]):
            k=(a,b) if a<b else (b,a)
            e=edges[k]
            if e: merge(i,e[0][0])
            e.append((i,a<b))
    if not fs: raise ValueError("no nondegenerate triangles")
    bounds=[[min(p[i] for p in vs),max(p[i] for p in vs)] for i in range(3)]
    dims=[round(b-a,5) for a,b in bounds]
    vol=defaultdict(float); fans=defaultdict(dict)
    for i,f in enumerate(fs):
        root=find(i)
        # A local origin per shell avoids cancellation far from (0, 0, 0).
        origin=vs[fs[root][0]]
        a=vsub(vs[f[0]],origin)
        b=vsub(vs[f[1]],origin)
        c=vsub(vs[f[2]],origin)
        vol[root]+=dot(a,cross(b,c))/6
        # Link graph: two faces meeting only at a vertex must be detected.
        for a,b,c in [(f[0],f[1],f[2]),(f[1],f[2],f[0]),(f[2],f[0],f[1])]:
            links=fans[a];links.setdefault(b,set()).add(c);links.setdefault(c,set()).add(b)
    bad_links=0
    for links in fans.values():
        if any(len(neighbors)!=2 for neighbors in links.values()):
            bad_links+=1;continue
        todo=[next(iter(links))]; seen=set()
        while todo:
            n=todo.pop()
            if n in seen:continue
            seen.add(n);todo.extend(links[n]-seen)
        if len(seen)!=len(links):bad_links+=1
    result=dict(units=units,triangles=len(fs)+bad,vertices=len(vs),dimensions=dims,
        boundary_edges=sum(len(e)==1 for e in edges.values()),
        nonmanifold_edges=sum(len(e)>2 for e in edges.values()),
        winding_conflicts=sum(len(e)==2 and e[0][1]==e[1][1] for e in edges.values()),
        degenerate_triangles=bad,duplicate_triangles=sum(n-1 for n in dup.values()),
        nonmanifold_vertex_links=bad_links,components=len(vol),
        nonpositive_volume_components=sum(v<=1e-9 for v in vol.values()),
        signed_volume=round(sum(vol.values()),4))
    result['topology_pass']=not any(result[k] for k in TOPOLOGY_ERRORS)
    result['bed_180mm_axis_aligned_fit']=all(x<=180.001 for x in dims) if units in ('millimeter','assumed millimeter') else None
    return result

def stl(data):
    if len(data)>=84 and 84+50*struct.unpack_from('<I',data,80)[0]==len(data):
        tris=(tuple(tuple(t[3+3*i:6+3*i]) for i in range(3)) for t in struct.iter_unpack('<12fH',data[84:]))
    else:
        text=data.decode('ascii')
        pts=[tuple(map(float,m)) for m in re.findall(r'^\s*vertex\s+(\S+)\s+(\S+)\s+(\S+)\s*$',text,re.M)]
        if not pts or len(pts)%3:raise ValueError('invalid STL vertices')
        tris=(pts[i:i+3] for i in range(0,len(pts),3))
    return mesh(tris,'assumed millimeter')

mesh_cache={}; stl_cache={}; records=[]; archives=[]
def model(data,name):
    h=sha(data)
    rec={'asset':name,'sha256':h,'bytes':len(data)}
    try:
        if name.lower().endswith('.stl'):
            if h not in stl_cache:stl_cache[h]=stl(data)
            rec.update(stl_cache[h])
        else:
            with zipfile.ZipFile(BytesIO(data)) as z:
                rec['zip_crc_pass']=z.testzip() is None
                parts=[]
                for n in z.namelist():
                    if not n.endswith('.model'):continue
                    root=ET.fromstring(z.read(n));u=root.get('unit','millimeter')
                    for ob in root.findall('.//{*}object'):
                        m=ob.find('{*}mesh')
                        if m is None:continue
                        verts=[tuple(float(v.attrib[i]) for i in ('x','y','z')) for v in m.findall('./{*}vertices/{*}vertex')]
                        ts=[tuple(int(t.attrib[i]) for i in ('v1','v2','v3')) for t in m.findall('./{*}triangles/{*}triangle')]
                        if not verts or not ts or any(i<0 or i>=len(verts) for t in ts for i in t):raise ValueError('invalid mesh indices')
                        key=sha(json.dumps([u,verts,ts],separators=(',',':')).encode())
                        if key not in mesh_cache:mesh_cache[key]=mesh(([verts[i] for i in t] for t in ts),u)
                        parts.append({'path':n,'object':ob.get('id'),'geometry_sha256':key,**mesh_cache[key]})
                if not parts:raise ValueError('no explicit mesh')
                rec['parts']=parts;rec['topology_pass']=all(p['topology_pass'] for p in parts)
                rec['embedded_gcode']=sum(n.endswith('.gcode') for n in z.namelist())
                md5s=[]
                for n in z.namelist():
                    if n.endswith('.gcode.md5') and n[:-4] in z.namelist():
                        expected=z.read(n).decode('ascii').split()[0].lower()
                        md5s.append(expected==hashlib.md5(z.read(n[:-4])).hexdigest())
                rec['gcode_md5_checked']=len(md5s);rec['gcode_md5_pass']=all(md5s) if md5s else None
    except (ValueError,IndexError,KeyError,UnicodeError,ET.ParseError,zipfile.BadZipFile,struct.error) as e:
        rec['error']=str(e);rec['topology_pass']=False
    records.append(rec)
def audit(root):
    for p in sorted(root.rglob('*')):
        if not p.is_file():continue
        name=str(p.relative_to(root))
        if p.suffix.lower() in ('.stl','.3mf'):model(p.read_bytes(),name)
        elif p.suffix.lower()=='.zip':
            try:
                with zipfile.ZipFile(p) as z:
                    check={'archive':name,'sha256':sha(p.read_bytes()),'crc_pass':z.testzip() is None,'checksums_total':0,'failed_checksums':[]}
                    if 'SHA256SUMS.txt' in z.namelist():
                        for line in z.read('SHA256SUMS.txt').decode().splitlines():
                            if not line.strip():continue
                            digest,member=line.split(maxsplit=1);member=member.lstrip('*')
                            check['checksums_total']+=1
                            if member not in z.namelist() or sha(z.read(member))!=digest:check['failed_checksums'].append(member)
                    archives.append(check)
                    for n in z.namelist():
                        if n.lower().endswith(('.stl','.3mf')):model(z.read(n),name+'::'+n)
            except (zipfile.BadZipFile,ValueError) as e:archives.append({'archive':name,'error':str(e)})
if __name__=='__main__':
    t=time.perf_counter(); root=Path(sys.argv[1]);audit(root)
    out={'scope':'exact exported meshes; 3MF per explicit mesh object before build transforms; 1e-6 coordinate weld; not physical print or self-intersection certification','wall_s':round(time.perf_counter()-t,3),'records':records,'archives':archives,'unique_stl_payloads':len(stl_cache),'unique_3mf_meshes':len(mesh_cache)}
    Path(sys.argv[2]).write_text(json.dumps(out,indent=2))
    print('model files',len(records),'topology passes',sum(r['topology_pass'] for r in records),'unique STL',len(stl_cache),'unique 3MF meshes',len(mesh_cache),'archives',len(archives),'seconds',out['wall_s'])
    for r in records:
        if not r['topology_pass']:print('FAIL',r['asset'],r.get('error') or {k:r.get(k) for k in TOPOLOGY_ERRORS})
    print('archive checks',archives)
