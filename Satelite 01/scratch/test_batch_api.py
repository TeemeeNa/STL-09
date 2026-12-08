import json, urllib.request, time

with open('thailand.geojson', 'r', encoding='utf-8') as f:
    gj = json.load(f)

def ring_centroid(ring):
    xs = [pt[0] for pt in ring]
    ys = [pt[1] for pt in ring]
    return sum(ys) / len(ys), sum(xs) / len(xs)

centroids = []
for feat in gj['features']:
    name = feat['properties']['name']
    geom = feat['geometry']
    if geom['type'] == 'Polygon':
        lat, lng = ring_centroid(geom['coordinates'][0])
    elif geom['type'] == 'MultiPolygon':
        # largest outer ring
        largest = max(geom['coordinates'], key=lambda poly: len(poly[0]))
        lat, lng = ring_centroid(largest[0])
    centroids.append((name, round(lat, 4), round(lng, 4)))

print(f'Computed {len(centroids)} centroids. Sample:', centroids[:3])

t0 = time.time()
lats = ','.join(str(c[1]) for c in centroids)
lngs = ','.join(str(c[2]) for c in centroids)

url_aq = f'https://air-quality-api.open-meteo.com/v1/air-quality?latitude={lats}&longitude={lngs}&current=pm10,pm2_5,us_aqi&timezone=Asia/Bangkok'
with urllib.request.urlopen(url_aq, timeout=20) as r:
    aq_data = json.loads(r.read().decode())

print(f'AQ fetched {len(aq_data)} provinces in {time.time()-t0:.2f}s. Sample:', aq_data[0].get('current'))

t1 = time.time()
url_wx = f'https://api.open-meteo.com/v1/forecast?latitude={lats}&longitude={lngs}&current=temperature_2m,relative_humidity_2m,precipitation,soil_temperature_0cm,soil_moisture_0_to_1cm&daily=precipitation_sum,et0_fao_evapotranspiration,temperature_2m_max&past_days=7&forecast_days=1&timezone=Asia/Bangkok'
with urllib.request.urlopen(url_wx, timeout=20) as r:
    wx_data = json.loads(r.read().decode())

print(f'WX fetched {len(wx_data)} provinces in {time.time()-t1:.2f}s. Sample:', wx_data[0].get('current'))
