from flask import Flask, render_template, jsonify, send_from_directory
from datetime import datetime, timezone
import json
import os
import time
import urllib.request
import urllib.error

app = Flask(__name__)

# ---------------------------------------------------------------------------
# Load authoritative 77-province boundaries & compute centroids from thailand.geojson
# ---------------------------------------------------------------------------
GEOJSON_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'thailand.geojson')


def _ring_centroid(ring):
    xs = [pt[0] for pt in ring]
    ys = [pt[1] for pt in ring]
    return round(sum(ys) / len(ys), 4), round(sum(xs) / len(xs), 4)


def load_province_centroids():
    with open(GEOJSON_PATH, 'r', encoding='utf-8') as f:
        gj = json.load(f)
    centroids = []
    for feat in gj.get('features', []):
        name = feat['properties']['name']
        geom = feat['geometry']
        if geom['type'] == 'Polygon':
            lat, lng = _ring_centroid(geom['coordinates'][0])
        elif geom['type'] == 'MultiPolygon':
            largest = max(geom['coordinates'], key=lambda poly: len(poly[0]))
            lat, lng = _ring_centroid(largest[0])
        else:
            continue
        centroids.append({'name': name, 'lat': lat, 'lng': lng})
    return centroids


PROVINCE_CENTROIDS = load_province_centroids()

# In-memory TTL caches (no fabricated fallbacks if upstream fails)
_CACHE = {
    'env': {'ts': 0, 'data': None},
    'eonet': {'ts': 0, 'data': None},
    'province_history': {}
}
ENV_TTL_SEC = 900       # 15 minutes
EONET_TTL_SEC = 900     # 15 minutes
HISTORY_TTL_SEC = 1800  # 30 minutes


def _fetch_json(url, timeout=20):
    req = urllib.request.Request(url, headers={'User-Agent': 'ThailandEnvIntel/3.0'})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode('utf-8'))


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/thailand-data.js')
def thailand_data():
    return send_from_directory('.', 'thailand-data.js')


@app.route('/thailand.geojson')
def thailand_geojson():
    return send_from_directory('.', 'thailand.geojson')


@app.route('/creator.jpg')
def creator_img():
    return send_from_directory('.', 'creator.jpg')


@app.route('/api/environment')
def get_environment():
    """Fetch real-time Air Quality (Copernicus CAMS / Open-Meteo) and
    Weather / Water Balance (ECMWF / GFS / Open-Meteo) for all 77 provinces."""
    now = time.time()
    if _CACHE['env']['data'] and (now - _CACHE['env']['ts'] < ENV_TTL_SEC):
        return jsonify(_CACHE['env']['data'])

    lats = ','.join(str(p['lat']) for p in PROVINCE_CENTROIDS)
    lngs = ','.join(str(p['lng']) for p in PROVINCE_CENTROIDS)

    aq_url = (
        f'https://air-quality-api.open-meteo.com/v1/air-quality'
        f'?latitude={lats}&longitude={lngs}'
        f'&current=pm10,pm2_5,us_aqi&timezone=Asia/Bangkok'
    )
    wx_url = (
        f'https://api.open-meteo.com/v1/forecast'
        f'?latitude={lats}&longitude={lngs}'
        f'&current=temperature_2m,relative_humidity_2m,precipitation,soil_temperature_0cm,soil_moisture_0_to_1cm'
        f'&daily=precipitation_sum,et0_fao_evapotranspiration,temperature_2m_max'
        f'&past_days=7&forecast_days=1&timezone=Asia/Bangkok'
    )

    try:
        aq_list = _fetch_json(aq_url, timeout=20)
        wx_list = _fetch_json(wx_url, timeout=20)
    except Exception as exc:
        return jsonify({
            'available': False,
            'error': f'Upstream environmental API unreachable: {exc}',
            'provinces': {}
        }), 503

    provinces_out = {}
    sample_aq_time = None
    sample_wx_time = None

    for idx, p in enumerate(PROVINCE_CENTROIDS):
        aq_item = aq_list[idx] if idx < len(aq_list) else {}
        wx_item = wx_list[idx] if idx < len(wx_list) else {}

        aq_cur = aq_item.get('current', {})
        wx_cur = wx_item.get('current', {})
        wx_daily = wx_item.get('daily', {})

        if not sample_aq_time and aq_cur.get('time'):
            sample_aq_time = aq_cur.get('time')
        if not sample_wx_time and wx_cur.get('time'):
            sample_wx_time = wx_cur.get('time')

        # Compute 7-day actual totals (exclude today's partial forecast day if 8 entries)
        precip_arr = [v for v in (wx_daily.get('precipitation_sum') or [])[:7] if v is not None]
        et0_arr = [v for v in (wx_daily.get('et0_fao_evapotranspiration') or [])[:7] if v is not None]
        tmax_arr = [v for v in (wx_daily.get('temperature_2m_max') or [])[:7] if v is not None]

        rain_7d = round(sum(precip_arr), 1) if precip_arr else None
        et0_7d = round(sum(et0_arr), 1) if et0_arr else None
        water_balance_7d = round(rain_7d - et0_7d, 1) if (rain_7d is not None and et0_7d is not None) else None
        tmax_avg_7d = round(sum(tmax_arr) / len(tmax_arr), 1) if tmax_arr else None

        provinces_out[p['name']] = {
            'lat': p['lat'],
            'lng': p['lng'],
            'pm25': aq_cur.get('pm2_5'),
            'pm10': aq_cur.get('pm10'),
            'aqi': aq_cur.get('us_aqi'),
            'aq_time': aq_cur.get('time'),
            'temp_2m': wx_cur.get('temperature_2m'),
            'humidity': wx_cur.get('relative_humidity_2m'),
            'precip_now': wx_cur.get('precipitation'),
            'soil_temp_0cm': wx_cur.get('soil_temperature_0cm'),
            'soil_moisture': wx_cur.get('soil_moisture_0_to_1cm'),
            'wx_time': wx_cur.get('time'),
            'rain_7d': rain_7d,
            'et0_7d': et0_7d,
            'water_balance_7d': water_balance_7d,
            'tmax_avg_7d': tmax_avg_7d
        }

    payload = {
        'available': True,
        'fetched_at': datetime.now(timezone.utc).isoformat(),
        'aq_time': sample_aq_time,
        'wx_time': sample_wx_time,
        'sources': {
            'air_quality': 'Copernicus CAMS / Open-Meteo Air Quality API (Hourly, ~40 km grid)',
            'weather': 'ECMWF / NOAA GFS via Open-Meteo Forecast API (15-min/Daily, ~9-11 km grid)'
        },
        'province_count': len(provinces_out),
        'provinces': provinces_out
    }
    _CACHE['env'] = {'ts': now, 'data': payload}
    return jsonify(payload)


@app.route('/api/province/<path:name>')
def get_province_history(name):
    """Fetch real 7-day daily/hourly history for a specific province centroid."""
    match = next((p for p in PROVINCE_CENTROIDS if p['name'].lower() == name.lower()), None)
    if not match:
        return jsonify({'available': False, 'error': 'Province not found'}), 404

    now = time.time()
    cached = _CACHE['province_history'].get(match['name'])
    if cached and (now - cached['ts'] < HISTORY_TTL_SEC):
        return jsonify(cached['data'])

    lat, lng = match['lat'], match['lng']
    aq_url = (
        f'https://air-quality-api.open-meteo.com/v1/air-quality'
        f'?latitude={lat}&longitude={lng}'
        f'&hourly=pm2_5,pm10,us_aqi&past_days=7&forecast_days=1&timezone=Asia/Bangkok'
    )
    wx_url = (
        f'https://api.open-meteo.com/v1/forecast'
        f'?latitude={lat}&longitude={lng}'
        f'&daily=precipitation_sum,et0_fao_evapotranspiration,temperature_2m_max,temperature_2m_min'
        f'&past_days=7&forecast_days=1&timezone=Asia/Bangkok'
    )

    try:
        aq = _fetch_json(aq_url, timeout=15)
        wx = _fetch_json(wx_url, timeout=15)
    except Exception as exc:
        return jsonify({'available': False, 'error': f'Failed to fetch province history: {exc}'}), 503

    # Aggregate hourly PM2.5/PM10 into daily averages for past 7 days
    hourly_t = aq.get('hourly', {}).get('time', [])
    hourly_pm25 = aq.get('hourly', {}).get('pm2_5', [])
    hourly_pm10 = aq.get('hourly', {}).get('pm10', [])

    daily_aq = {}
    for i, ts in enumerate(hourly_t):
        day = ts[:10]
        if day not in daily_aq:
            daily_aq[day] = {'pm25': [], 'pm10': []}
        if i < len(hourly_pm25) and hourly_pm25[i] is not None:
            daily_aq[day]['pm25'].append(hourly_pm25[i])
        if i < len(hourly_pm10) and hourly_pm10[i] is not None:
            daily_aq[day]['pm10'].append(hourly_pm10[i])

    days = sorted(daily_aq.keys())[:7]
    aq_daily_labels = days
    aq_daily_pm25 = [round(sum(daily_aq[d]['pm25']) / len(daily_aq[d]['pm25']), 1) if daily_aq[d]['pm25'] else None for d in days]
    aq_daily_pm10 = [round(sum(daily_aq[d]['pm10']) / len(daily_aq[d]['pm10']), 1) if daily_aq[d]['pm10'] else None for d in days]

    wx_daily = wx.get('daily', {})
    wx_dates = (wx_daily.get('time') or [])[:7]
    wx_rain = (wx_daily.get('precipitation_sum') or [])[:7]
    wx_et0 = (wx_daily.get('et0_fao_evapotranspiration') or [])[:7]
    wx_tmax = (wx_daily.get('temperature_2m_max') or [])[:7]

    payload = {
        'available': True,
        'province': match['name'],
        'lat': lat,
        'lng': lng,
        'air_daily': {
            'dates': aq_daily_labels,
            'pm25_avg': aq_daily_pm25,
            'pm10_avg': aq_daily_pm10
        },
        'weather_daily': {
            'dates': wx_dates,
            'rain_mm': wx_rain,
            'et0_mm': wx_et0,
            'tmax_c': wx_tmax
        }
    }
    _CACHE['province_history'][match['name']] = {'ts': now, 'data': payload}
    return jsonify(payload)


@app.route('/api/eonet')
def get_eonet_events():
    """Fetch live natural hazard events from NASA EONET v3 API."""
    now = time.time()
    if _CACHE['eonet']['data'] and (now - _CACHE['eonet']['ts'] < EONET_TTL_SEC):
        return jsonify(_CACHE['eonet']['data'])

    url = 'https://eonet.gsfc.nasa.gov/api/v3/events?status=open&limit=100'
    try:
        raw = _fetch_json(url, timeout=15)
    except Exception as exc:
        return jsonify({
            'available': False,
            'error': f'NASA EONET API unreachable: {exc}',
            'thailand_events': [],
            'sea_events': []
        }), 503

    thailand_events = []
    sea_events = []
    for ev in raw.get('events', []):
        geoms = ev.get('geometry', [])
        if not geoms:
            continue
        latest_geom = geoms[-1]
        coords = latest_geom.get('coordinates', [])
        if latest_geom.get('type') != 'Point' or len(coords) < 2:
            continue
        lng, lat = coords[0], coords[1]
        item = {
            'id': ev.get('id'),
            'title': ev.get('title'),
            'categories': [c.get('title') for c in ev.get('categories', [])],
            'date': latest_geom.get('date'),
            'lat': lat,
            'lng': lng,
            'link': ev.get('link')
        }
        # Thailand bounding box: lat 5.5..20.5, lng 97.3..105.7
        if 5.5 <= lat <= 20.5 and 97.3 <= lng <= 105.7:
            thailand_events.append(item)
        # Southeast Asia bounding box: lat -10..28, lng 90..130
        if -10.0 <= lat <= 28.0 and 90.0 <= lng <= 130.0:
            sea_events.append(item)

    payload = {
        'available': True,
        'fetched_at': datetime.now(timezone.utc).isoformat(),
        'source': 'NASA Earth Observatory Natural Event Tracker (EONET v3)',
        'global_open_count': len(raw.get('events', [])),
        'thailand_events': thailand_events,
        'sea_events': sea_events
    }
    _CACHE['eonet'] = {'ts': now, 'data': payload}
    return jsonify(payload)


if __name__ == '__main__':
    app.run(debug=True, port=5000)
