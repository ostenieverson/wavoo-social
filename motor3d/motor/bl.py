import sys,runpy,os
import bpy
a=sys.argv; s=a[a.index('-P')+1]
sys.path.insert(0,os.path.dirname(os.path.abspath(s)))
try: runpy.run_path(s,run_name='__main__')
finally: sys.stdout.flush()
