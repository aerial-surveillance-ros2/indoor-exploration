python3 - <<'PY'
import xml.etree.ElementTree as ET
import os

f=os.path.expanduser("~/classroom_model/1111.dae")
root=ET.parse(f).getroot()
ns={'c':'http://www.collada.org/2005/11/COLLADASchema'}

print("\n--- GEOMETRY NAMES ---")
for g in root.findall('.//c:library_geometries/c:geometry',ns):
    name=g.get('name','')
    gid=g.get('id','')
    if any(x in (name+' '+gid).lower()
           for x in ['chair','desk','table','seat','furniture']):
        print("ID:",gid,"NAME:",name)

print("\n--- VISUAL SCENE NODE NAMES ---")
for n in root.findall('.//c:library_visual_scenes/c:visual_scene//c:node',ns):
    print("ID:",n.get('id'),"NAME:",n.get('name'))

print("\n--- COMPLETE ---")
PY