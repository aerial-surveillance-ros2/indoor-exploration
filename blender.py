python3 - <<'PY'
import xml.etree.ElementTree as ET
r=ET.parse('1111.dae').getroot()
ns={'c':'http://www.collada.org/2005/11/COLLADASchema'}
print("Geometry count:",len(r.findall('.//c:library_geometries/c:geometry',ns)))
print("Furniture-like names:")
for g in r.findall('.//c:library_geometries/c:geometry',ns):
    n=(g.get('name','')+' '+g.get('id','')).lower()
    if any(x in n for x in ['chair','desk','table','seat']):
        print(g.get('id'),g.get('name'))
PY