"""Plan serial frame batches without changing picture, audio or renderer settings."""
import argparse, ctypes, json, os, platform, shutil, subprocess, sys
from pathlib import Path

GIB=1024**3
def available_ram():
    try:
        if sys.platform=='win32':
            class Memory(ctypes.Structure):
                _fields_=[('length',ctypes.c_uint32),('load',ctypes.c_uint32)]+[(f'q{i}',ctypes.c_uint64) for i in range(7)]
            m=Memory()
            m.length=ctypes.sizeof(m)
            if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)):
                return m.q1
        elif sys.platform=='darwin':
            import re
            vm=subprocess.check_output(['vm_stat'],text=True,timeout=5)
            size=int(re.search(r'page size of (\d+)',vm)[1])
            return int(re.search(r'Pages free:\s+(\d+)',vm)[1])*size
        else:
            for row in Path('/proc/meminfo').read_text().splitlines():
                if row.startswith('MemAvailable:'):
                    return int(row.split()[1])*1024
    except (OSError,ValueError,AttributeError,TypeError,subprocess.SubprocessError):
        pass
    return None

def schedule(first,last,cpus,ram,free,width=1080,height=1920,fps=24,seconds=None):
    if min(first,cpus,width,height,fps)<1 or last<first or (seconds is not None and seconds<=0):
        raise ValueError('Invalid range, format or measured frame time')
    # This is the approved ink renderer's four-byte raw buffer layout.
    needed=(last-first+1)*width*height*4+2*GIB
    threads=max(1,min(cpus-1, int(ram//(2*GIB)) if ram else 1))
    cap=12 if not ram or ram<6*GIB else 48 if ram<16*GIB else 96
    batch=min(cap, max(1,int(300/seconds))) if seconds else min(cap,threads*6)
    holds=[]
    if free<needed:
        holds.append("Insufficient space for all raw frames and finishing reserve")
    if ram is not None and ram<2*GIB:
        holds.append("Insufficient available RAM. Free memory or use another authorized host")
    return dict(os=platform.system(),machine=platform.machine(),logical_cpus=cpus,
        available_bytes=ram,free_bytes=free,required_bytes=needed,
        blender_threads=threads,parallel_jobs=1,width=width,height=height,fps=fps,
        renderer="original CPU ink, sequential metadata writes",holds=holds,
        batches=[] if holds else [[a,min(last,a+batch-1)] for a in range(first,last+1,batch)])

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('project',type=Path)
    for key,default in [('first',1),('last',1560),('width',1080),('height',1920),('fps',24)]:
        ap.add_argument('--'+key,type=int,default=default)
    ap.add_argument('--seconds-per-frame',type=float)
    args=ap.parse_args()
    project=args.project.resolve(strict=True)
    if not project.is_dir():
        ap.error("Use the working project directory")
    plan=schedule(args.first,args.last,os.cpu_count() or 1,available_ram(),
        shutil.disk_usage(project).free,args.width,args.height,args.fps,args.seconds_per_frame)
    print(json.dumps(plan,indent=2))
    return 2 if plan['holds'] else 0
if __name__=='__main__':
    raise SystemExit(main())
