"""FOCI CP00: read-only environment and dataset inventory (Python 3.10+)."""
import argparse, csv, json, os, platform, shutil, sys, zipfile, tarfile, subprocess
from pathlib import Path
from datetime import datetime, timezone
from importlib import metadata
from collections import Counter
ROOT = Path(r'D:\48\481\New Papers\Fract_Fract_Paper\Experiments')
PACKAGES = ['numpy','scipy','pandas','networkx','scikit-image','Pillow','matplotlib','psutil','pymetis','highspy','ortools','joblib','pytest','numba']
IMAGES = {'.jpg','.jpeg','.png','.bmp','.tif','.tiff','.ppm','.pgm','.gif','.webp'}
GRAPHS = {'.graph','.mtx','.edges','.edgelist','.gr','.metis','.mm','.mat','.gml','.graphml'}
def family(p):
    s=str(p).lower()
    for name, keys in [('BSDS500',('bsds','berkeley')),('USC-SIPI',('sipi','usc-sipi')),('Walshaw',('walshaw',)),('SuiteSparse',('suitesparse','matrix market'))]:
        if any(k in s for k in keys): return name
    return 'UNCLASSIFIED'
def kind(p):
    s=str(p).lower(); ext=Path(s).suffix
    if ext in IMAGES:return 'image'
    if ext in GRAPHS:return 'graph_candidate'
    if s.endswith(('.zip','.tar','.tar.gz','.tgz','.tar.bz2','.tar.xz','.7z','.rar','.gz')):return 'archive'
    return 'other'
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--root',type=Path,default=ROOT);ap.add_argument('--scan',type=Path,action='append',default=[]);a=ap.parse_args()
    root=a.root.resolve(); data=root/'Data'; code=root/'Code'; results=root/'Results'
    for p in (data,code,results):p.mkdir(parents=True,exist_ok=True)
    out=results/'CP00';out.mkdir(exist_ok=True)
    errors=[]; rows=[]; members=[]; seen=set()
    def err(p,e):errors.append({'path':str(p),'error':str(e)})
    packages={}
    for p in PACKAGES:
        try:packages[p]=metadata.version(p)
        except metadata.PackageNotFoundError:packages[p]=None
    env={'timestamp_utc':datetime.now(timezone.utc).isoformat(),'root':str(root),'python':sys.version,'executable':sys.executable,'platform':platform.platform(),'processor':platform.processor(),'logical_cpus':os.cpu_count(),'packages':packages,'disk':dict(zip(('total','used','free'),shutil.disk_usage(root))),'ram_total_bytes':None,'ram_available_bytes':None,'physical_cpus':None}
    try:
        import psutil
        vm=psutil.virtual_memory();env.update(ram_total_bytes=vm.total,ram_available_bytes=vm.available,physical_cpus=psutil.cpu_count(logical=False))
    except Exception as e:
        if os.name=='nt':
            try:
                import ctypes
                class MEM(ctypes.Structure):
                    _fields_=[('length',ctypes.c_ulong),('load',ctypes.c_ulong)]+[(k,ctypes.c_ulonglong) for k in ('total','avail','page_total','page_avail','virtual_total','virtual_avail','extended')]
                m=MEM();m.length=ctypes.sizeof(m)
                if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)):raise OSError('GlobalMemoryStatusEx failed')
                env.update(ram_total_bytes=m.total,ram_available_bytes=m.avail)
            except Exception as ex:err('memory',ex)
        else:err('memory',e)
    for base in [data,*a.scan]:
        if not base.is_dir():err(base,'Scan directory missing');continue
        for folder,dirs,files in os.walk(base,followlinks=False,onerror=lambda e:err(base,e)):
            dirs.sort();files.sort()
            for name in files:
                p=Path(folder)/name
                try:
                    key=os.path.normcase(str(p.resolve()))
                    if key in seen:continue
                    seen.add(key); st=p.stat(); k=kind(p)
                    rows.append({'path':str(p),'family':family(p),'kind':k,'bytes':st.st_size})
                    if k=='archive':
                        if p.suffix.lower()=='.zip':
                            with zipfile.ZipFile(p) as z:
                                for x in z.infolist():
                                    if not x.is_dir():members.append({'archive':str(p),'member':x.filename,'family':family(str(p)+'/'+x.filename),'kind':kind(x.filename),'bytes':x.file_size})
                        elif str(p).lower().endswith(('.tar','.tar.gz','.tgz','.tar.bz2','.tar.xz')):
                            with tarfile.open(p,'r:*') as z:
                                for x in z:
                                    if x.isfile():members.append({'archive':str(p),'member':x.name,'family':family(str(p)+'/'+x.name),'kind':kind(x.name),'bytes':x.size})
                        else:err(p,'Archive format not inventoried; manual inspection required')
                except Exception as e:err(p,e)
    def writecsv(name,fields,records):
        with (out/name).open('w',newline='',encoding='utf-8-sig') as f:
            w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(records)
    writecsv('dataset_inventory.csv',['path','family','kind','bytes'],rows)
    writecsv('archive_inventory.csv',['archive','member','family','kind','bytes'],members)
    writecsv('audit_errors.csv',['path','error'],errors)
    (out/'environment.json').write_text(json.dumps(env,indent=2),encoding='utf-8')
    counts=Counter((r['family'],r['kind']) for r in rows+members)
    summary={'checkpoint':'CP00','status':'REVIEW_REQUIRED' if errors or not any(r['kind'] in ('image','graph_candidate') for r in rows+members) else 'INVENTORY_COMPLETE','files':len(rows),'archive_members':len(members),'errors':len(errors),'candidate_counts':[{'family':f,'kind':k,'count':n} for (f,k),n in sorted(counts.items())],'missing_packages':[p for p,v in packages.items() if v is None],'limitations':'Filename-based classification only; no content validation, archive extraction, deduplication by content, or dataset eligibility certification. Missing optional packages are not installation failures.'}
    (out/'summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
    dest=results/'CP00_Results.zip'
    with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as z:
        for name in ['environment.json','dataset_inventory.csv','archive_inventory.csv','audit_errors.csv','summary.json']:z.write(out/name,name)
    print(json.dumps(summary,indent=2));print('Upload:',dest)
if __name__=='__main__':main()
