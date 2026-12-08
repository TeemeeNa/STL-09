import json

with open('thailand-data.js', 'r', encoding='utf-8') as f:
    text = f.read()

# Extract existing Thai names & regions
start = text.find('const THAILAND_PROVINCES_GEOJSON = ') + len('const THAILAND_PROVINCES_GEOJSON = ')
end = text.find(';\n', start)
old_provinces = json.loads(text[start:end])

meta_map = {}
for feat in old_provinces['features']:
    p = feat['properties']
    meta_map[p['name']] = {
        'name_th': p.get('name_th', p['name']),
        'region': p.get('region', '')
    }

# Extract mask and border
mask_idx = text.find('const THAILAND_MASK_GEOJSON = ')
mask_and_border = text[mask_idx:]

# Load authentic QGIS/GIS boundary GeoJSON
with open('thailand.geojson', 'r', encoding='utf-8') as f:
    raw_gj = json.load(f)

def ring_centroid(ring):
    xs = [pt[0] for pt in ring]
    ys = [pt[1] for pt in ring]
    return round(sum(ys) / len(ys), 4), round(sum(xs) / len(xs), 4)

clean_features = []
for feat in raw_gj['features']:
    name = feat['properties']['name']
    geom = feat['geometry']
    if geom['type'] == 'Polygon':
        lat, lng = ring_centroid(geom['coordinates'][0])
    elif geom['type'] == 'MultiPolygon':
        largest = max(geom['coordinates'], key=lambda poly: len(poly[0]))
        lat, lng = ring_centroid(largest[0])
    else:
        lat, lng = 13.75, 100.50

    m = meta_map.get(name, {'name_th': name, 'region': ''})
    clean_features.append({
        'type': 'Feature',
        'properties': {
            'name': name,
            'name_th': m['name_th'],
            'region': m['region'],
            'lat': lat,
            'lng': lng
        },
        'geometry': geom
    })

clean_gj = {
    'type': 'FeatureCollection',
    'features': clean_features
}

out = (
    '// Authentic Thailand 77-Province GeoJSON Boundaries (from thailand.geojson), '
    'Inverted Mask & National Perimeter\n'
    '// Zero fabricated environmental metrics — all environmental data is fetched live from verified APIs.\n'
    'const THAILAND_PROVINCES_GEOJSON = ' + json.dumps(clean_gj, ensure_ascii=False) + ';\n\n'
    + mask_and_border
)

with open('thailand-data.js', 'w', encoding='utf-8') as f:
    f.write(out)

print(f'Cleaned thailand-data.js: {len(clean_features)} provinces, {len(out)} bytes')
