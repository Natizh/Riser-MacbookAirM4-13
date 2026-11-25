"""Measure the original STEP files; no geometry is changed.

Requires CadQuery (audit run: 2.7.0). Run from the repository root:
    python tools/measure_models.py
Outputs docs/geometry-measurements.json with exact inputs and measurements.
"""
from pathlib import Path
import cadquery as cq
import math,json,hashlib
ROOT=Path(__file__).resolve().parents[1]
NAMES=[('reference','Raiser_v08_RIFERIMENTO_IDENTICO_STAMPATO',0),('minus1','Raiser_v08_appoggi_ridotti_1p0mm',1),('minus1p5','Raiser_v08_appoggi_ridotti_1p5mm',1.5),('minus2','Raiser_v08_appoggi_ridotti_2p0mm_TEST',2)]

def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def plane_data(face):
 n=face.normalAt();c=face.Center();b=face.BoundingBox()
 return {'area_mm2':face.Area(),'normal':list(n.toTuple()),'center_mm':list(c.toTuple()),'inclination_deg':math.degrees(math.acos(max(-1,min(1,n.z)))),'bounds_mm':[b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]}
def plane_z(plane,x,y):
 nx,ny,nz=plane['normal'];cx,cy,cz=plane['center_mm'];return cz-(nx*(x-cx)+ny*(y-cy))/nz

report={'measurement_tool':'CadQuery','measurement_tool_version':cq.__version__,'units':'mm, mm^3, degrees','angle_definition':'Upward support-face normal versus +Z; equivalent to support plane versus the XY base plane. This is not a measured laptop pitch.','gap_definition':'Vertical difference between the left pad plane and central roof plane at x=9 mm, y=35 mm. Sub-micrometre residuals are retained in JSON and rounded to nominal 0 mm in the documentation.','models':[]}
base=cq.importers.importStep(str(ROOT/'cad/v08'/f'{NAMES[0][1]}.step')).val()
for key,stem,reduction in NAMES:
 path=ROOT/'cad/v08'/f'{stem}.step';shape=cq.importers.importStep(str(path)).val();bb=shape.BoundingBox()
 upper=[plane_data(f) for f in shape.Faces() if f.geomType()=='PLANE' and f.normalAt().z>.95 and f.Area()>100]
 roof=max(upper,key=lambda f:f['area_mm2'])
 left=max((f for f in upper if f['center_mm'][0]<22 and f['center_mm'][2]>10),key=lambda f:f['area_mm2'])
 right=max((f for f in upper if f['center_mm'][0]>185 and f['center_mm'][2]>10),key=lambda f:f['area_mm2'])
 item={'id':key,'step_file':str(path.relative_to(ROOT)),'step_sha256':digest(path),'stl_file':str(path.with_suffix('.stl').relative_to(ROOT)),'stl_sha256':digest(path.with_suffix('.stl')),'nominal_pad_reduction_mm':reduction,'bounding_box_mm':[bb.xlen,bb.ylen,bb.zlen],'valid_solid':shape.isValid(),'solid_count':len(shape.Solids()),'volume_mm3':shape.Volume(),'left_pad_plane':left,'right_pad_plane':right,'central_roof_plane':roof,'pad_step_above_central_roof_at_y35_mm':plane_z(left,9,35)-plane_z(roof,9,35),'added_material_vs_reference_mm3':shape.cut(base).Volume(),'removed_material_vs_reference_mm3':base.cut(shape).Volume()}
 assert item['valid_solid'] and item['solid_count']==1 and abs(item['added_material_vs_reference_mm3'])<1e-6
 report['models'].append(item)
source=cq.importers.importStep(str(ROOT/'cad/v07/Raiser_v07_provato.step')).val()
report['reference_vs_v7_source_symmetric_difference_mm3']=[base.cut(source).Volume(),source.cut(base).Volume()]
report['jigs']=[]
for p in sorted((ROOT/'cad/v08').glob('Dima*.step')):
 s=cq.importers.importStep(str(p)).val();b=s.BoundingBox();report['jigs'].append({'file':str(p.relative_to(ROOT)),'sha256':digest(p),'valid_solid':s.isValid(),'solid_count':len(s.Solids()),'bounding_box_mm':[b.xlen,b.ylen,b.zlen]})
p=ROOT/'docs/geometry-measurements.json';p.write_text(json.dumps(report,indent=2)+'\n');print(p)
for row in report['models']:print(row['id'],row['bounding_box_mm'],row['left_pad_plane']['inclination_deg'],row['pad_step_above_central_roof_at_y35_mm'])
