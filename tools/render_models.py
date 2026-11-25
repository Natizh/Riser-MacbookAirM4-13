"""Render the supplied STL geometry in Blender, without geometry modifiers.

Run: blender -b -t 8 --python tools/render_models.py -- reference
Or omit the final name to render every view. Coordinates in the STL are mm;
only a uniform 0.001 unit conversion is used for the Blender scene.
"""
from pathlib import Path
import sys,struct,math,hashlib,json
import bpy
from mathutils import Vector
ROOT=Path(__file__).resolve().parents[1]
MODELS=ROOT/'cad/v08'
JOBS={
 'reference':('Raiser_v08_RIFERIMENTO_IDENTICO_STAMPATO.stl','cad-reference.png','top'),
 'minus1':('Raiser_v08_appoggi_ridotti_1p0mm.stl','cad-v08-minus1.png','top'),
 'minus1p5':('Raiser_v08_appoggi_ridotti_1p5mm.stl','cad-v08-minus1p5.png','top'),
 'minus2':('Raiser_v08_appoggi_ridotti_2p0mm_TEST.stl','cad-v08-mesh.png','top'),
 'underside':('Raiser_v08_RIFERIMENTO_IDENTICO_STAMPATO.stl','cad-reference-underside.png','underside'),
 'jig':('Dima_v08_battute_verticali_lati_retro.stl','cad-jig-v08.png','jig'),
}

def load_stl(path):
 data=path.read_bytes();count=struct.unpack_from('<I',data,80)[0]
 if len(data)!=84+50*count:raise ValueError('Unexpected binary STL length')
 vertices=[];faces=[];indices={}
 for i in range(count):
  values=struct.unpack_from('<12fH',data,84+50*i);face=[]
  for k in (3,6,9):
   point=tuple(values[k:k+3]);key=point
   if key not in indices:indices[key]=len(vertices);vertices.append(tuple(x*.001 for x in point))
   face.append(indices[key])
  faces.append(face)
 mesh=bpy.data.meshes.new(path.stem);mesh.from_pydata(vertices,[],faces);mesh.update()
 obj=bpy.data.objects.new(path.stem,mesh);bpy.context.collection.objects.link(obj)
 bpy.context.view_layer.objects.active=obj;obj.select_set(True)
 # Shading normals only. No bevel, subdivision, remesh or shape changes.
 bpy.ops.object.shade_smooth_by_angle(angle=math.radians(32),keep_sharp_edges=True)
 return obj

def material(name,color,roughness=.48,metallic=0):
 m=bpy.data.materials.new(name);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*color,1);p.inputs['Roughness'].default_value=roughness;p.inputs['Metallic'].default_value=metallic
 return m

def aim(obj,point):obj.rotation_euler=(Vector(point)-obj.location).to_track_quat('-Z','Y').to_euler()

def area(name,position,power,size,target,color=(1,1,1)):
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=color;o=bpy.data.objects.new(name,d);bpy.context.collection.objects.link(o);o.location=position;aim(o,target)

def render(name):
 source,out,view=JOBS[name];bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
 obj=load_stl(MODELS/source)
 obj.data.materials.append(material('teal polymer',(.018,.24,.28),.42,.08))
 if view=='underside':
  # Rigid rotation only: show the opposite face; preserve every feature.
  obj.rotation_euler.x=math.pi;bpy.context.view_layer.update()
  points=[obj.matrix_world@Vector(c) for c in obj.bound_box];obj.location.z-=min(v.z for v in points)
 bpy.context.view_layer.update();bounds=[obj.matrix_world@Vector(c) for c in obj.bound_box]
 center=Vector(tuple((min(v[i] for v in bounds)+max(v[i] for v in bounds))/2 for i in range(3)))
 bpy.ops.mesh.primitive_plane_add(size=200,location=(center.x,center.y,-.0003));ground=bpy.context.object;ground.name='studio floor';ground.data.materials.append(material('navy floor',(.011,.018,.027),.65))
 scene=bpy.context.scene;scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.cycles.samples=256;scene.cycles.use_denoising=False;scene.cycles.use_adaptive_sampling=True;scene.cycles.adaptive_threshold=.03;scene.cycles.adaptive_min_samples=32;scene.cycles.seed=0
 scene.render.resolution_x=1800;scene.render.resolution_y=1100;scene.render.resolution_percentage=100
 scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGB';scene.render.film_transparent=False
 scene.world.use_nodes=True;scene.world.node_tree.nodes['Background'].inputs[0].default_value=(.09,.13,.19,1);scene.world.node_tree.nodes['Background'].inputs[1].default_value=.12
 camera_data=bpy.data.cameras.new('camera');camera=bpy.data.objects.new('camera',camera_data);bpy.context.collection.objects.link(camera);scene.camera=camera
 camera_data.type='ORTHO';camera_data.ortho_scale=.267 if view!='jig' else .377;camera_data.lens=50
 camera.location=center+Vector((.245,-.39,.31 if view!='jig' else .36));aim(camera,center)
 area('soft key',center+Vector((-.10,-.16,.36)),.55,.25,center,(.85,.94,1))
 area('right fill',center+Vector((.27,.02,.25)),.22,.20,center,(.65,.87,1))
 area('back rim',center+Vector((-.13,.20,.29)),.80,.23,center,(.6,1,1))
 scene.view_settings.view_transform='AgX';scene.view_settings.look='AgX - Medium High Contrast';scene.view_settings.exposure=0
 scene.render.filepath=str(ROOT/'assets'/out);bpy.ops.render.render(write_still=True)
 manifest_path=ROOT/'assets/render-manifest.json'
 records=json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
 records[name]={'source_stl':'cad/v08/'+source,'source_sha256':hashlib.sha256((MODELS/source).read_bytes()).hexdigest(),'image':'assets/'+out,'renderer':'Blender '+bpy.app.version_string+' / Cycles CPU','image_sha256':hashlib.sha256((ROOT/'assets'/out).read_bytes()).hexdigest(),'geometry_modifiers':[],'unit_conversion_mm_to_m':.001,'view':view}
 manifest_path.write_text(json.dumps(records,indent=2)+'\n')
 print('RENDERED',name,'SOURCE_SHA256',records[name]['source_sha256'],'OUTPUT',out,flush=True)

if __name__=='__main__':
 names=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else list(JOBS)
 for name in names:render(name)
