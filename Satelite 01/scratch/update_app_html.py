with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Make #topbar flex-wrap and add .badge-unavailable
old_topbar_css = """    #topbar {
      position: fixed;
      top: 16px;
      left: 16px;
      right: 460px;
      z-index: 900;
      display: flex;
      align-items: center;
      gap: 10px;
      pointer-events: none;
    }"""

new_topbar_css = """    #topbar {
      position: fixed;
      top: 16px;
      left: 16px;
      right: 460px;
      z-index: 900;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 8px;
      pointer-events: none;
    }"""

assert old_topbar_css in html, "Could not find #topbar CSS"
html = html.replace(old_topbar_css, new_topbar_css, 1)

old_badge_hist = """    .badge-historical {
      display: inline-flex;
      align-items: center;
      gap: 4px;
      font-size: 9px;
      font-weight: 700;
      padding: 2px 6px;
      border-radius: 9999px;
      background: rgba(14, 165, 233, 0.15);
      color: #38bdf8;
      border: 1px solid rgba(14, 165, 233, 0.3);
      white-space: nowrap;
    }"""

new_badge_hist = old_badge_hist + """
    .badge-unavailable {
      display: inline-flex;
      align-items: center;
      gap: 4px;
      font-size: 9px;
      font-weight: 700;
      padding: 2px 6px;
      border-radius: 9999px;
      background: rgba(148, 163, 184, 0.15);
      color: #cbd5e1;
      border: 1px solid rgba(148, 163, 184, 0.35);
      white-space: nowrap;
    }"""

assert old_badge_hist in html, "Could not find .badge-historical CSS"
html = html.replace(old_badge_hist, new_badge_hist, 1)

# 2. Update sidebar header agency-label default
html = html.replace(
    '<span id="agency-label">PCD · Open-Meteo · GISTDA</span>',
    '<span id="agency-label">Open-Meteo · NASA GIBS · EONET</span>'
)

# 3. Replace Methodology & Data Sources Modal with 100% honest, accurate transparency details
modal_start = html.find('<!-- ═══ METHODOLOGY & DATA SOURCES MODAL ═══ -->')
script_start = html.find('<script>', modal_start)
assert modal_start != -1 and script_start != -1, "Could not locate modal/script boundaries"

new_modal = """<!-- ═══ METHODOLOGY & DATA SOURCES MODAL ═══ -->
  <div id="limitations-modal" style="display:none;position:fixed;inset:0;background:rgba(2,6,23,0.82);backdrop-filter:blur(8px);z-index:2000;align-items:center;justify-content:center;">
    <div style="background:#fff;border-radius:20px;padding:26px;width:100%;max-width:600px;margin:0 20px;max-height:85vh;overflow-y:auto;font-size:12px;color:#374151;box-shadow:0 20px 60px rgba(0,0,0,0.4);">
      <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:16px;border-bottom:1px solid #f1f5f9;padding-bottom:12px;">
        <div>
          <div style="font-size:16px;font-weight:700;color:#0f172a;">แหล่งข้อมูล ความโปร่งใส และข้อจำกัดทางวิชาการ</div>
          <div style="font-size:11px;color:#64748b;margin-top:2px;">Data Transparency, Resolution & Verifiable Sources (Zero Mock Data)</div>
        </div>
        <button onclick="closeLimitationsModal()" style="background:#f1f5f9;border:none;width:30px;height:30px;border-radius:8px;cursor:pointer;font-size:14px;color:#64748b;display:flex;align-items:center;justify-content:center;">✕</button>
      </div>

      <div style="display:flex;flex-direction:column;gap:12px;">
        <div style="background:#f0fdf4;border:1px solid #bbf7d0;border-radius:12px;padding:12px;">
          <div style="display:flex;align-items:center;gap:6px;margin-bottom:4px;">
            <span class="badge-realtime">🟢 เรียลไทม์ (Real-time / Hourly)</span>
            <strong style="color:#166534;">ข้อมูลตรวจวัดและแบบจำลองบรรยากาศสด</strong>
          </div>
          <p style="color:#15803d;line-height:1.6;margin:0;">
            • <strong>คุณภาพอากาศ (PM2.5, PM10, US AQI):</strong> Copernicus CAMS ผ่าน Open-Meteo Air Quality API อัปเดตรายชั่วโมง ความละเอียดเชิงพื้นที่ ~40 กม. ณ พิกัดกึ่งกลาง (Centroid) ของทั้ง 77 จังหวัด<br>
            • <strong>อุณหภูมิและความชื้นในดิน:</strong> ECMWF / NOAA GFS ผ่าน Open-Meteo Forecast API อัปเดตทุก 15 นาที–1 ชม. (~9–11 กม.)<br>
            • <strong>เรดาร์ฝนสด:</strong> RainViewer Open API อัปเดตทุก 10 นาที (ขยายภาพเหนือ Zoom 7 ด้วย <code>maxNativeZoom: 7</code>)<br>
            • <strong>ภัยพิบัติธรรมชาติ (NASA EONET v3):</strong> รายงานเหตุการณ์ไฟป่า พายุ และน้ำท่วมแบบเปิดจาก NASA Earth Observatory
          </p>
        </div>

        <div style="background:#fefce8;border:1px solid #fef08a;border-radius:12px;padding:12px;">
          <div style="display:flex;align-items:center;gap:6px;margin-bottom:4px;">
            <span class="badge-periodic">🟡 ข้อมูลดาวเทียมตามรอบ (Periodic Satellite)</span>
            <strong style="color:#854d0e;">NASA Earthdata GIBS (MODIS Terra)</strong>
          </div>
          <p style="color:#713f12;line-height:1.6;margin:0;">
            • <strong>พืชพรรณ NDVI:</strong> <code>MODIS_Terra_NDVI_8Day</code> รอบประกอบภาพ 8 วัน ความละเอียด 250–500 ม.<br>
            • <strong>อุณหภูมิผิวดิน (LST):</strong> <code>MODIS_Terra_L3_Land_Surface_Temp_Daily_Day</code> รายวัน ความละเอียด ~1 กม.<br>
            • <strong>ภาพถ่ายดาวเทียมสีจริง:</strong> <code>MODIS_Terra_CorrectedReflectance_TrueColor</code> รายวัน (~250 ม.)<br>
            • <strong>ข้อจำกัด:</strong> ภาพดาวเทียมย่านแสงและอินฟราเรดอาจถูกบดบังด้วยเมฆในฤดูฝน
          </p>
        </div>

        <div style="background:#eff6ff;border:1px solid #bfdbfe;border-radius:12px;padding:12px;">
          <div style="display:flex;align-items:center;gap:6px;margin-bottom:4px;">
            <span class="badge-historical">🔵 ข้อมูลอ้างอิงภูมิสารสนเทศ (GIS Reference)</span>
            <strong style="color:#1e40af;">ขอบเขตจังหวัดและโครงสร้างพื้นฐานน้ำ</strong>
          </div>
          <p style="color:#1e3a8a;line-height:1.6;margin:0;">
            • <strong>ขอบเขต 77 จังหวัด:</strong> ข้อมูลเวกเตอร์ภูมิสารสนเทศ <code>thailand.geojson</code><br>
            • <strong>เขื่อน 35 แห่งและแม่น้ำสายหลัก:</strong> พิกัดและระดับความจุอ่างออกแบบ (MCM) เพื่อการอ้างอิงทางภูมิศาสตร์
          </p>
        </div>

        <div style="background:#f8fafc;border:1px solid #cbd5e1;border-radius:12px;padding:12px;">
          <div style="display:flex;align-items:center;gap:6px;margin-bottom:4px;">
            <span class="badge-unavailable">⚪ ข้อมูลที่ยังไม่เชื่อมต่อ (Unavailable)</span>
            <strong style="color:#334155;">ไม่มีการสร้างข้อมูลปลอมทดแทน</strong>
          </div>
          <p style="color:#475569;line-height:1.6;margin:0;">
            • <strong>คุณภาพน้ำผิวดิน (pH, DO, ความขุ่น) และปริมาณน้ำในเขื่อนรายวัน (%):</strong> หน่วยงานต้นทาง (PCD, กทม., RID SWOC) ยังไม่มี Open API สาธารณะแบบเปิด ระบบจึงแสดงสถานะ "ยังไม่พร้อมใช้งาน" แทนการจำลองตัวเลข
          </p>
        </div>
      </div>

      <div style="margin-top:18px;text-align:right;">
        <button onclick="closeLimitationsModal()"
          style="padding:9px 24px;background:#0f172a;color:#fff;border:none;border-radius:10px;font-size:12px;font-weight:600;cursor:pointer;transition:background 0.15s;">
          รับทราบข้อมูล
        </button>
      </div>
    </div>
  </div>

  """

# 4. Replace <script>...</script> with clean 100% real-data implementation
new_script = r"""<script>
// ═══════════════════════════════════════════════════════
//  CATEGORIES & SUBCATEGORIES CONFIGURATION (100% VERIFIABLE SOURCES)
// ═══════════════════════════════════════════════════════
const CATEGORIES = [
  {
    id: 'air',
    name: 'คุณภาพอากาศ',
    nameEn: 'Air Quality',
    icon: '💨',
    subcategories: [
      {
        id: 'pm25',
        name: 'ฝุ่นละออง PM2.5',
        icon: '🌫️',
        currency: 'realtime',
        currencyLabel: '🟢 รายชั่วโมง',
        source: 'Copernicus CAMS / Open-Meteo Air Quality',
        resolution: '~40 กม. (พิกัดกึ่งกลางจังหวัด)',
        description: 'ค่าความเข้มข้นฝุ่นละอองขนาดเล็กไม่เกิน 2.5 ไมครอน (µg/m³) จริงรายชั่วโมงจากแบบจำลองบรรยากาศ Copernicus CAMS',
        limitations: 'เป็นค่าจากการจำลองชั้นบรรยากาศระดับภูมิภาค อาจต่างจากเครื่องวัดริมถนนเฉพาะจุด',
        filters: [
          { id: 'all', label: 'ทั้งหมด', color: '#38bdf8' },
          { id: 'good', label: 'ดี (≤25 µg)', color: '#22c55e' },
          { id: 'moderate', label: 'ปานกลาง (25-37.5)', color: '#eab308' },
          { id: 'high', label: 'เริ่มมีผล (>37.5)', color: '#f97316' },
          { id: 'critical', label: 'มีผลกระทบ (>75)', color: '#dc2626' }
        ]
      },
      {
        id: 'pm10',
        name: 'ฝุ่นละออง PM10',
        icon: '🌪️',
        currency: 'realtime',
        currencyLabel: '🟢 รายชั่วโมง',
        source: 'Copernicus CAMS / Open-Meteo Air Quality',
        resolution: '~40 กม. (พิกัดกึ่งกลางจังหวัด)',
        description: 'ค่าความเข้มข้นฝุ่นละอองขนาดไม่เกิน 10 ไมครอน (µg/m³) จริงรายชั่วโมง',
        limitations: 'ค่าจากการจำลองชั้นบรรยากาศระดับจังหวัด',
        filters: [
          { id: 'all', label: 'ทั้งหมด', color: '#38bdf8' },
          { id: 'good', label: 'ดี (≤50)', color: '#22c55e' },
          { id: 'moderate', label: 'ปานกลาง (50-80)', color: '#eab308' },
          { id: 'critical', label: 'สูง (>80)', color: '#dc2626' }
        ]
      },
      {
        id: 'aqi',
        name: 'ดัชนีคุณภาพอากาศ (US AQI)',
        icon: '🫁',
        currency: 'realtime',
        currencyLabel: '🟢 รายชั่วโมง',
        source: 'Open-Meteo Air Quality (US EPA AQI)',
        resolution: '~40 กม.',
        description: 'ดัชนีคุณภาพอากาศมาตรฐาน US EPA AQI คำนวณจากสารมลพิษจริงรายชั่วโมง',
        limitations: 'ใช้เกณฑ์ US EPA AQI (0–500)',
        filters: [
          { id: 'all', label: 'ทั้งหมด', color: '#38bdf8' },
          { id: 'good', label: 'ดี (0-50)', color: '#22c55e' },
          { id: 'moderate', label: 'ปานกลาง (51-100)', color: '#eab308' },
          { id: 'high', label: 'เริ่มมีผล (101-150)', color: '#f97316' },
          { id: 'critical', label: 'มีผลกระทบ (>150)', color: '#dc2626' }
        ]
      }
    ]
  },
  {
    id: 'water_resources',
    name: 'ทรัพยากรน้ำและสมดุลน้ำ',
    nameEn: 'Water & Hydrological Balance',
    icon: '🌊',
    subcategories: [
      {
        id: 'water_balance',
        name: 'สมดุลน้ำ 7 วัน (ฝน − คายระเหย)',
        icon: '💧',
        currency: 'periodic',
        currencyLabel: '🟡 รอบ 7 วัน',
        source: 'ECMWF / GFS via Open-Meteo (FAO-56 ET₀)',
        resolution: '~9–11 กม.',
        description: 'ผลต่างระหว่างปริมาณฝนสะสม 7 วันจริง กับค่าการคายระเหยอ้างอิง FAO-56 (Rainfall − ET₀) เพื่อประเมินภาวะน้ำเกินหรือขาดดุล',
        limitations: 'ไม่รวมน้ำท่าที่ไหลมาจากลุ่มน้ำตอนบนหรือการปล่อยน้ำจากเขื่อน',
        filters: [
          { id: 'all', label: 'ทั้งหมด', color: '#38bdf8' },
          { id: 'surplus', label: 'น้ำเกินดุล (>0 มม.)', color: '#06b6d4' },
          { id: 'balanced', label: 'ขาดดุลเล็กน้อย (-25..0)', color: '#22c55e' },
          { id: 'deficit', label: 'ขาดดุลน้ำ (<-25 มม.)', color: '#f97316' }
        ]
      },
      {
        id: 'soil_moisture',
        name: 'ความชื้นในดินชั้นบน (0-1 ซม.)',
        icon: '🪴',
        currency: 'realtime',
        currencyLabel: '🟢 ทุก 15 นาที',
        source: 'ECMWF / Open-Meteo Soil Moisture',
        resolution: '~9–11 กม.',
        description: 'ปริมาณความชื้นเชิงปริมาตรในดินชั้นบน (m³/m³) จริง สำหรับติดตามความชุ่มชื้นทางการเกษตร',
        limitations: 'เป็นค่าแบบจำลองผิวดิน 0–1 ซม. อาจต่างจากการวัดความชื้นรากพืชเชิงลึก',
        filters: [
          { id: 'all', label: 'ทั้งหมด', color: '#38bdf8' },
          { id: 'wet', label: 'ชุ่มชื้น (≥0.30)', color: '#06b6d4' },
          { id: 'normal', label: 'ปานกลาง (0.18-0.30)', color: '#22c55e' },
          { id: 'dry', label: 'ดินแห้ง (<0.18)', color: '#f97316' }
        ]
      },
      {
        id: 'dams_rivers',
        name: 'เขื่อนหลัก 35 แห่งและแม่น้ำสายหลัก',
        icon: '🏞️',
        currency: 'historical',
        currencyLabel: '🔵 อ้างอิงภูมิศาสตร์',
        source: 'RID Geographic Coordinates & Hydrological Reference',
        resolution: 'พิกัดตำแหน่งจริง',
        description: 'แสดงตำแหน่งพิกัดจริงและความจุออกแบบ (MCM) ของเขื่อนหลัก 35 แห่งและแม่น้ำสายหลัก (ไม่จำลอง % น้ำรายวัน)',
        limitations: 'ข้อมูล % น้ำกักเก็บรายวันต้องเชื่อมต่อ RID SWOC API โดยตรง จึงแสดงเฉพาะพิกัดและความจุออกแบบจริง',
        filters: [
          { id: 'all', label: 'ทั้งหมด', color: '#38bdf8' }
        ]
      }
    ]
  },
  {
    id: 'water_quality',
    name: 'คุณภาพน้ำผิวดิน',
    nameEn: 'Surface Water Quality',
    icon: '🧪',
    subcategories: [
      {
        id: 'water_stations',
        name: 'สถานะสถานีตรวจวัด (PCD / กทม.)',
        icon: '🔬',
        currency: 'unavailable',
        currencyLabel: '⚪ ยังไม่เชื่อมต่อ',
        source: 'กรมควบคุมมลพิษ (PCD) / กทม. (ไม่มี Open API)',
        resolution: 'รายสถานี',
        description: 'ตรวจสอบสถานะการเชื่อมต่อข้อมูลคุณภาพน้ำผิวดิน (pH, DO, ความขุ่น) — ระบบไม่สร้างข้อมูลปลอมเมื่อไม่มีแหล่งข้อมูลเปิด',
        limitations: 'ยังไม่มีการเชื่อมต่อ API สาธารณะจาก PCD หรือสำนักการระบายน้ำ กทม.',
        filters: [
          { id: 'all', label: 'ทั้งหมด', color: '#94a3b8' }
        ]
      }
    ]
  },
  {
    id: 'land',
    name: 'พืชพรรณและพื้นผิวดิน',
    nameEn: 'Land, Vegetation & Temperature',
    icon: '🌿',
    subcategories: [
      {
        id: 'surface_temp',
        name: 'อุณหภูมิอากาศและผิวดินสด',
        icon: '🌡️',
        currency: 'realtime',
        currencyLabel: '🟢 ทุก 15 นาที',
        source: 'ECMWF / NOAA GFS via Open-Meteo',
        resolution: '~9–11 กม.',
        description: 'อุณหภูมิผิวดิน (Soil Temp 0 cm) และอุณหภูมิอากาศที่ระดับ 2 เมตร (°C) จริงในปัจจุบัน',
        limitations: 'วัด ณ พิกัดกึ่งกลางของแต่ละจังหวัด',
        filters: [
          { id: 'all', label: 'ทั้งหมด', color: '#38bdf8' },
          { id: 'cool', label: 'เย็นสบาย (<26°C)', color: '#06b6d4' },
          { id: 'warm', label: 'อุ่น (26-32°C)', color: '#eab308' },
          { id: 'hot', label: 'ร้อน (>32°C)', color: '#ef4444' }
        ]
      },
      {
        id: 'nasa_ndvi',
        name: 'ดัชนีพืชพรรณดาวเทียม (NASA NDVI)',
        icon: '🛰️',
        currency: 'periodic',
        currencyLabel: '🟡 รอบ 8 วัน',
        source: 'NASA Earthdata GIBS (MODIS Terra NDVI 8-Day)',
        resolution: '250–500 ม. (Raster Satellite Layer)',
        description: 'ซ้อนทับภาพถ่ายดาวเทียมความเขียวขจีของพืชพรรณ (NDVI) จริงจาก NASA MODIS Terra บนแผนที่ประเทศไทย',
        limitations: 'เป็นภาพรวมรอบ 8 วันล่าสุดของ NASA GIBS บริเวณที่มีเมฆหนาอาจไม่สมบูรณ์',
        filters: [
          { id: 'all', label: 'ทั้งหมด', color: '#38bdf8' }
        ]
      },
      {
        id: 'nasa_lst',
        name: 'อุณหภูมิผิวดินดาวเทียม (NASA LST)',
        icon: '🔥',
        currency: 'periodic',
        currencyLabel: '🟡 รายวัน (NASA)',
        source: 'NASA Earthdata GIBS (MODIS Terra LST Day)',
        resolution: '~1 กม. (Raster Satellite Layer)',
        description: 'ภาพรังสีความร้อนพื้นผิวโลกช่วงกลางวันจริงจากดาวเทียม NASA MODIS Terra',
        limitations: 'พื้นที่ที่มีเมฆปกคลุมจะไม่สามารถตรวจวัดอุณหภูมิผิวดินได้ (แสดงเป็นช่องว่างโปร่งใส)',
        filters: [
          { id: 'all', label: 'ทั้งหมด', color: '#38bdf8' }
        ]
      },
      {
        id: 'nasa_truecolor',
        name: 'ภาพถ่ายดาวเทียมสีจริง (NASA MODIS)',
        icon: '🌍',
        currency: 'periodic',
        currencyLabel: '🟡 รายวัน (NASA)',
        source: 'NASA Earthdata GIBS (MODIS Terra True Color)',
        resolution: '~250 ม.',
        description: 'ภาพถ่ายดาวเทียมสีจริงล่าสุดจาก NASA MODIS Terra เห็นเมฆ ป่าไม้ และภูมิประเทศจริง',
        limitations: 'ขึ้นอยู่กับรอบโคจรล่าสุดที่มีใน NASA GIBS',
        filters: [
          { id: 'all', label: 'ทั้งหมด', color: '#38bdf8' }
        ]
      }
    ]
  },
  {
    id: 'risks',
    name: 'ความเสี่ยงและภัยพิบัติธรรมชาติ',
    nameEn: 'Environmental Risks',
    icon: '⚠️',
    subcategories: [
      {
        id: 'rain_radar',
        name: 'เรดาร์ตรวจวัดกลุ่มฝนสด',
        icon: '📡',
        currency: 'realtime',
        currencyLabel: '🟢 ทุก 10 นาที',
        source: 'RainViewer / TMD Doppler Radar Feed',
        resolution: 'ระดับภูมิภาค (maxNativeZoom: 7)',
        description: 'ภาพสะท้อนเรดาร์กลุ่มฝนและความรุนแรงของเมฆฝน (dBZ) ย้อนหลังและปัจจุบัน ซูมได้ทุกระดับโดยไม่เกิดข้อความแจ้งเตือน',
        limitations: 'ระบบขยายภาพเหนือ Zoom 7 เพื่อความคมชัดในการนำทาง',
        filters: [
          { id: 'all', label: 'ทั้งหมด', color: '#38bdf8' }
        ]
      },
      {
        id: 'nasa_eonet',
        name: 'ภัยพิบัติธรรมชาติสด (NASA EONET)',
        icon: '🌋',
        currency: 'realtime',
        currencyLabel: '🟢 NASA Live',
        source: 'NASA EONET v3 API (Open Natural Events)',
        resolution: 'พิกัดเหตุการณ์จริง',
        description: 'ดึงข้อมูลเหตุการณ์ภัยพิบัติธรรมชาติที่กำลังเกิดขึ้นจริง (ไฟป่า พายุ น้ำท่วม) จาก NASA Earth Observatory',
        limitations: 'หากไม่มีเหตุการณ์ใหญ่ที่ NASA EONET บันทึกในไทยขณะนี้ ระบบจะแสดงจำนวนจริงเป็น 0 เหตุการณ์',
        filters: [
          { id: 'all', label: 'ทั้งหมด', color: '#38bdf8' }
        ]
      },
      {
        id: 'drought_deficit',
        name: 'ภาวะขาดดุลน้ำ 7 วัน (เสี่ยงแล้ง)',
        icon: '🏜️',
        currency: 'periodic',
        currencyLabel: '🟡 รอบ 7 วัน',
        source: 'Open-Meteo (Rainfall − ET₀ & Soil Moisture)',
        resolution: '~9–11 กม.',
        description: 'ระบุจังหวัดที่มีภาวะขาดดุลน้ำสะสม (ฝนน้อยกว่าการคายระเหย) ร่วมกับความชื้นในดินต่ำ',
        limitations: 'เป็นการประเมินสมดุลน้ำทางอุตุนิยมวิทยาในรอบ 7 วันล่าสุด',
        filters: [
          { id: 'all', label: 'ทั้งหมด', color: '#38bdf8' },
          { id: 'deficit', label: 'ขาดดุลสูง (<-25 มม.)', color: '#ef4444' },
          { id: 'moderate', label: 'เฝ้าระวัง (-25..0 มม.)', color: '#eab308' },
          { id: 'safe', label: 'สมดุลปกติ (>0 มม.)', color: '#22c55e' }
        ]
      }
    ]
  }
];

// ═══════════════════════════════════════════════════════
//  STATE
// ═══════════════════════════════════════════════════════
let activeCategoryId = 'air';
let activeSubcategoryId = 'pm25';
let expandedCategoryId = 'air';
let activeFilter = 'all';
let selectedProvince = null;
let currentChart = null;
let isMenuCollapsed = false;

// Real Data Store (No mock data!)
let liveEnvStatus = 'loading'; // 'loading' | 'ready' | 'unavailable'
let liveEnvMeta = { aq_time: null, wx_time: null, fetched_at: null, error: null, mode: null };
let liveProvinceData = {}; // keyed by exact GeoJSON province name
let eonetState = { status: 'loading', thailand_events: [], sea_events: [], global_open_count: 0, error: null };

let provinceLayerGroup = null;
let maskLayer = null;
let nationalBorderLayer = null;
let damLayerGroup = null;
let riverLayerGroup = null;
let eonetLayerGroup = null;
let gibsTileLayer = null;

// Radar state
let radarTileLayer = null;
let radarHost = 'https://tilecache.rainviewer.com';
let radarFrames = [];
let currentFrameIndex = 0;
let radarPlayTimer = null;
let isRadarActive = false;

// ═══════════════════════════════════════════════════════
//  VERIFIED GEOGRAPHIC REFERENCES (35 DAMS & RIVERS — NO FAKE LIVE %)
// ═══════════════════════════════════════════════════════
const THAILAND_35_DAMS = [
  { id: 'dam-1', name: 'เขื่อนภูมิพล', name_en: 'Bhumibol Dam', province: 'Tak', lat: 17.2435, lng: 98.9732, capacityMCM: 13462, type: 'Large Dam' },
  { id: 'dam-2', name: 'เขื่อนสิริกิติ์', name_en: 'Sirikit Dam', province: 'Uttaradit', lat: 17.7661, lng: 100.5574, capacityMCM: 9510, type: 'Large Dam' },
  { id: 'dam-3', name: 'เขื่อนศรีนครินทร์', name_en: 'Srinagarind Dam', province: 'Kanchanaburi', lat: 14.4042, lng: 99.1294, capacityMCM: 17745, type: 'Large Dam' },
  { id: 'dam-4', name: 'เขื่อนวชิราลงกรณ', name_en: 'Vajiralongkorn Dam', province: 'Kanchanaburi', lat: 14.7983, lng: 98.5997, capacityMCM: 8860, type: 'Large Dam' },
  { id: 'dam-5', name: 'เขื่อนป่าสักชลสิทธิ์', name_en: 'Pasak Jolasid Dam', province: 'Lopburi', lat: 14.8624, lng: 101.1257, capacityMCM: 960, type: 'Irrigation' },
  { id: 'dam-6', name: 'เขื่อนอุบลรัตน์', name_en: 'Ubol Ratana Dam', province: 'Khon Kaen', lat: 16.7733, lng: 102.6247, capacityMCM: 2431, type: 'Multipurpose' },
  { id: 'dam-7', name: 'เขื่อนสิรินธร', name_en: 'Sirindhorn Dam', province: 'Ubon Ratchathani', lat: 15.2014, lng: 105.4294, capacityMCM: 1966, type: 'Large Dam' },
  { id: 'dam-8', name: 'เขื่อนจุฬาภรณ์', name_en: 'Chulabhorn Dam', province: 'Chaiyaphum', lat: 16.5369, lng: 101.6528, capacityMCM: 164, type: 'Hydro' },
  { id: 'dam-9', name: 'เขื่อนรัชชประภา (เชี่ยวหลาน)', name_en: 'Ratchaprapha Dam', province: 'Surat Thani', lat: 8.9717, lng: 98.8169, capacityMCM: 5639, type: 'Large Dam' },
  { id: 'dam-10', name: 'เขื่อนบางลาง', name_en: 'Bang Lang Dam', province: 'Yala', lat: 6.1558, lng: 101.2722, capacityMCM: 1454, type: 'Hydro' },
  { id: 'dam-11', name: 'เขื่อนขุนด่านปราการชล', name_en: 'Khun Dan Prakan Chon Dam', province: 'Nakhon Nayok', lat: 14.3142, lng: 101.3211, capacityMCM: 224, type: 'Irrigation' },
  { id: 'dam-12', name: 'เขื่อนแก่งกระจาน', name_en: 'Kaeng Krachan Dam', province: 'Phetchaburi', lat: 12.9103, lng: 99.6358, capacityMCM: 710, type: 'Multipurpose' },
  { id: 'dam-13', name: 'เขื่อนลำตะคอง', name_en: 'Lam Takhong Dam', province: 'Nakhon Ratchasima', lat: 14.8647, lng: 101.5583, capacityMCM: 314, type: 'Irrigation' },
  { id: 'dam-14', name: 'เขื่อนลำพระเพลิง', name_en: 'Lam Phra Phloeng Dam', province: 'Nakhon Ratchasima', lat: 14.5428, lng: 101.7694, capacityMCM: 155, type: 'Irrigation' },
  { id: 'dam-15', name: 'เขื่อนมูลบน', name_en: 'Mun Bon Dam', province: 'Nakhon Ratchasima', lat: 14.5122, lng: 102.1389, capacityMCM: 141, type: 'Irrigation' },
  { id: 'dam-16', name: 'เขื่อนลำปาว', name_en: 'Lam Pao Dam', province: 'Kalasin', lat: 16.6047, lng: 103.4358, capacityMCM: 1980, type: 'Irrigation' },
  { id: 'dam-17', name: 'เขื่อนน้ำอูน', name_en: 'Nam Oun Dam', province: 'Sakon Nakhon', lat: 17.2736, lng: 103.7431, capacityMCM: 520, type: 'Irrigation' },
  { id: 'dam-18', name: 'เขื่อนน้ำพุง', name_en: 'Nam Pung Dam', province: 'Sakon Nakhon', lat: 16.9733, lng: 103.9856, capacityMCM: 165, type: 'Hydro' },
  { id: 'dam-19', name: 'เขื่อนแม่งัดสมบูรณ์ชล', name_en: 'Mae Ngat Dam', province: 'Chiang Mai', lat: 19.1625, lng: 99.0417, capacityMCM: 265, type: 'Irrigation' },
  { id: 'dam-20', name: 'เขื่อนแม่กวงอุดมธารา', name_en: 'Mae Kuang Dam', province: 'Chiang Mai', lat: 18.9167, lng: 99.1239, capacityMCM: 263, type: 'Irrigation' },
  { id: 'dam-21', name: 'เขื่อนกิ่วลม', name_en: 'Kiew Lom Dam', province: 'Lampang', lat: 18.5208, lng: 99.6258, capacityMCM: 106, type: 'Irrigation' },
  { id: 'dam-22', name: 'เขื่อนกิ่วคอหมา', name_en: 'Kiew Kho Ma Dam', province: 'Lampang', lat: 18.7847, lng: 99.8514, capacityMCM: 170, type: 'Irrigation' },
  { id: 'dam-23', name: 'เขื่อนแม่มอก', name_en: 'Mae Mok Dam', province: 'Sukhothai', lat: 17.2667, lng: 99.4167, capacityMCM: 110, type: 'Irrigation' },
  { id: 'dam-24', name: 'เขื่อนทับเสลา', name_en: 'Thap Salao Dam', province: 'Uthai Thani', lat: 15.1167, lng: 99.4833, capacityMCM: 160, type: 'Irrigation' },
  { id: 'dam-25', name: 'เขื่อนกระเสียว', name_en: 'Kra Sieo Dam', province: 'Suphan Buri', lat: 14.8389, lng: 99.6639, capacityMCM: 240, type: 'Irrigation' },
  { id: 'dam-26', name: 'เขื่อนคลองสียัด', name_en: 'Khlong Si Yat Dam', province: 'Chachoengsao', lat: 13.4361, lng: 101.6278, capacityMCM: 420, type: 'Irrigation' },
  { id: 'dam-27', name: 'อ่างเก็บน้ำบางพระ', name_en: 'Bang Phra Reservoir', province: 'Chonburi', lat: 13.2144, lng: 100.9786, capacityMCM: 117, type: 'Water Supply' },
  { id: 'dam-28', name: 'อ่างเก็บน้ำหนองปลาไหล', name_en: 'Nong Pla Lai Reservoir', province: 'Rayong', lat: 12.9158, lng: 101.3217, capacityMCM: 164, type: 'Industrial' },
  { id: 'dam-29', name: 'อ่างเก็บน้ำดอกกราย', name_en: 'Dok Krai Reservoir', province: 'Rayong', lat: 12.8711, lng: 101.2186, capacityMCM: 71, type: 'Industrial' },
  { id: 'dam-30', name: 'อ่างเก็บน้ำประแสร์', name_en: 'Prasae Reservoir', province: 'Rayong', lat: 12.9739, lng: 101.5583, capacityMCM: 295, type: 'Multipurpose' },
  { id: 'dam-31', name: 'เขื่อนนฤบดินทรจินดา', name_en: 'Naruebodindrachinda Dam', province: 'Prachinburi', lat: 14.2058, lng: 101.9669, capacityMCM: 295, type: 'Irrigation' },
  { id: 'dam-32', name: 'เขื่อนปราณบุรี', name_en: 'Pran Buri Dam', province: 'Prachuap Khiri Khan', lat: 12.4167, lng: 99.8167, capacityMCM: 391, type: 'Irrigation' },
  { id: 'dam-33', name: 'เขื่อนห้วยหลวง', name_en: 'Huai Luang Dam', province: 'Udon Thani', lat: 17.3889, lng: 102.6639, capacityMCM: 135, type: 'Irrigation' },
  { id: 'dam-34', name: 'เขื่อนลำนางรอง', name_en: 'Lam Nang Rong Dam', province: 'Buriram', lat: 14.2833, lng: 102.8333, capacityMCM: 121, type: 'Irrigation' },
  { id: 'dam-35', name: 'เขื่อนแม่จาง', name_en: 'Mae Chang Dam', province: 'Lampang', lat: 18.2333, lng: 99.7167, capacityMCM: 108, type: 'Thermal Power' }
];

const THAILAND_RIVERS = [
  { name: 'แม่น้ำเจ้าพระยา', name_en: 'Chao Phraya River', type: 'main_river', coords: [[15.698, 100.125], [15.283, 100.252], [14.885, 100.404], [14.353, 100.568], [13.985, 100.531], [13.756, 100.501], [13.560, 100.595]] },
  { name: 'แม่น้ำปิง', name_en: 'Ping River', type: 'main_river', coords: [[19.712, 98.985], [18.790, 98.985], [18.235, 98.652], [17.243, 98.973], [16.485, 99.521], [15.698, 100.125]] },
  { name: 'แม่น้ำน่าน', name_en: 'Nan River', type: 'main_river', coords: [[19.255, 100.825], [18.785, 100.775], [17.766, 100.557], [16.825, 100.260], [15.698, 100.125]] },
  { name: 'แม่น้ำมูล', name_en: 'Mun River', type: 'main_river', coords: [[14.975, 102.105], [15.185, 103.485], [15.312, 104.325], [15.235, 105.485]] },
  { name: 'แม่น้ำชี', name_en: 'Chi River', type: 'main_river', coords: [[16.025, 101.885], [16.442, 102.835], [16.185, 103.305], [15.825, 104.152], [15.312, 104.325]] },
  { name: 'แม่น้ำท่าจีน', name_en: 'Tha Chin River', type: 'main_river', coords: [[15.283, 100.252], [14.838, 99.663], [14.475, 100.125], [14.025, 100.205], [13.542, 100.275]] },
  { name: 'แม่น้ำบางปะกง', name_en: 'Bang Pakong River', type: 'main_river', coords: [[14.055, 101.375], [13.785, 101.125], [13.498, 100.995]] }
];

// ═══════════════════════════════════════════════════════
//  MAP INIT (With maxNativeZoom support — zero warnings)
// ═══════════════════════════════════════════════════════
const map = L.map('map', {
  center: [13.2, 101.0],
  zoom: 6.2,
  minZoom: 5.0,
  maxZoom: 16.0,
  maxBounds: [[4.0, 95.0], [22.0, 108.0]],
  maxBoundsViscosity: 0.8,
  zoomControl: false
});

L.control.zoom({ position: 'bottomright' }).addTo(map);

// Custom map panes for proper layering
map.createPane('gibsPane');     map.getPane('gibsPane').style.zIndex     = 320;
map.createPane('radarPane');    map.getPane('radarPane').style.zIndex    = 350;
map.createPane('maskPane');     map.getPane('maskPane').style.zIndex     = 450;
                                map.getPane('maskPane').style.pointerEvents = 'none';
map.createPane('provincePane'); map.getPane('provincePane').style.zIndex = 500;
map.createPane('riverPane');    map.getPane('riverPane').style.zIndex    = 520;
map.createPane('borderPane');   map.getPane('borderPane').style.zIndex   = 550;
                                map.getPane('borderPane').style.pointerEvents = 'none';
map.createPane('markerPane');   map.getPane('markerPane').style.zIndex   = 600;

// ═══════════════════════════════════════════════════════
//  BASE LAYERS
// ═══════════════════════════════════════════════════════
const satelliteLayer = L.tileLayer(
  'https://{s}.google.com/vt/lyrs=y&x={x}&y={y}&z={z}',
  { maxZoom: 20, subdomains: ['mt0','mt1','mt2','mt3'], attribution: '© Google Earth' }
).addTo(map);

const darkLayer = L.tileLayer(
  'https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png',
  { maxZoom: 19, attribution: '© CARTO' }
);

function setBaseLayer(mode) {
  const sat  = document.getElementById('btn-sat');
  const dark = document.getElementById('btn-dark');
  if (mode === 'satellite') {
    map.removeLayer(darkLayer);
    satelliteLayer.addTo(map);
    sat.style.background = 'rgba(56,189,248,0.15)'; sat.style.color = '#38bdf8'; sat.style.fontWeight = '600';
    dark.style.background = 'none'; dark.style.color = '#64748b'; dark.style.fontWeight = '500';
  } else {
    map.removeLayer(satelliteLayer);
    darkLayer.addTo(map);
    dark.style.background = 'rgba(56,189,248,0.15)'; dark.style.color = '#38bdf8'; dark.style.fontWeight = '600';
    sat.style.background = 'none'; sat.style.color = '#64748b'; sat.style.fontWeight = '500';
  }
}

// ═══════════════════════════════════════════════════════
//  REAL-DATA INGESTION (Flask Backend + Direct Open-Meteo Fallback)
// ═══════════════════════════════════════════════════════
async function loadLiveEnvironmentData() {
  liveEnvStatus = 'loading';
  updateStatusBar();

  // 1. Try Flask backend (/api/environment)
  if (window.location.protocol !== 'file:') {
    try {
      const resp = await fetch('/api/environment');
      const data = await resp.json();
      if (resp.ok && data.available && data.provinces) {
        liveProvinceData = data.provinces;
        liveEnvMeta = {
          aq_time: data.aq_time,
          wx_time: data.wx_time,
          fetched_at: data.fetched_at,
          error: null,
          mode: 'flask_backend'
        };
        liveEnvStatus = 'ready';
        refreshAllViews();
        return;
      }
    } catch (e) {
      console.warn('Flask /api/environment unavailable, trying direct Open-Meteo CORS...', e);
    }
  }

  // 2. Direct browser fallback via Open-Meteo public CORS APIs using thailand.geojson centroids
  if (typeof THAILAND_PROVINCES_GEOJSON !== 'undefined') {
    try {
      const features = THAILAND_PROVINCES_GEOJSON.features;
      const lats = features.map(f => f.properties.lat).join(',');
      const lngs = features.map(f => f.properties.lng).join(',');

      const aqUrl = `https://air-quality-api.open-meteo.com/v1/air-quality?latitude=${lats}&longitude=${lngs}&current=pm10,pm2_5,us_aqi&timezone=Asia/Bangkok`;
      const wxUrl = `https://api.open-meteo.com/v1/forecast?latitude=${lats}&longitude=${lngs}&current=temperature_2m,relative_humidity_2m,precipitation,soil_temperature_0cm,soil_moisture_0_to_1cm&daily=precipitation_sum,et0_fao_evapotranspiration,temperature_2m_max&past_days=7&forecast_days=1&timezone=Asia/Bangkok`;

      const [aqResp, wxResp] = await Promise.all([fetch(aqUrl), fetch(wxUrl)]);
      if (!aqResp.ok || !wxResp.ok) throw new Error('Open-Meteo HTTP error');
      const [aqList, wxList] = await Promise.all([aqResp.json(), wxResp.json()]);

      const out = {};
      let sampleAqTime = null, sampleWxTime = null;

      features.forEach((f, idx) => {
        const name = f.properties.name;
        const aqCur = (aqList[idx] && aqList[idx].current) || {};
        const wxCur = (wxList[idx] && wxList[idx].current) || {};
        const wxDaily = (wxList[idx] && wxList[idx].daily) || {};

        if (!sampleAqTime && aqCur.time) sampleAqTime = aqCur.time;
        if (!sampleWxTime && wxCur.time) sampleWxTime = wxCur.time;

        const precipArr = (wxDaily.precipitation_sum || []).slice(0, 7).filter(v => v !== null);
        const et0Arr = (wxDaily.et0_fao_evapotranspiration || []).slice(0, 7).filter(v => v !== null);
        const tmaxArr = (wxDaily.temperature_2m_max || []).slice(0, 7).filter(v => v !== null);

        const rain7d = precipArr.length ? Math.round(precipArr.reduce((a,b)=>a+b,0) * 10) / 10 : null;
        const et07d = et0Arr.length ? Math.round(et0Arr.reduce((a,b)=>a+b,0) * 10) / 10 : null;
        const wb7d = (rain7d !== null && et07d !== null) ? Math.round((rain7d - et07d) * 10) / 10 : null;
        const tmaxAvg = tmaxArr.length ? Math.round((tmaxArr.reduce((a,b)=>a+b,0) / tmaxArr.length) * 10) / 10 : null;

        out[name] = {
          lat: f.properties.lat,
          lng: f.properties.lng,
          pm25: aqCur.pm2_5 ?? null,
          pm10: aqCur.pm10 ?? null,
          aqi: aqCur.us_aqi ?? null,
          aq_time: aqCur.time ?? null,
          temp_2m: wxCur.temperature_2m ?? null,
          humidity: wxCur.relative_humidity_2m ?? null,
          precip_now: wxCur.precipitation ?? null,
          soil_temp_0cm: wxCur.soil_temperature_0cm ?? null,
          soil_moisture: wxCur.soil_moisture_0_to_1cm ?? null,
          wx_time: wxCur.time ?? null,
          rain_7d: rain7d,
          et0_7d: et07d,
          water_balance_7d: wb7d,
          tmax_avg_7d: tmaxAvg
        };
      });

      liveProvinceData = out;
      liveEnvMeta = {
        aq_time: sampleAqTime,
        wx_time: sampleWxTime,
        fetched_at: new Date().toISOString(),
        error: null,
        mode: 'direct_open_meteo'
      };
      liveEnvStatus = 'ready';
      refreshAllViews();
      return;
    } catch (err) {
      liveEnvStatus = 'unavailable';
      liveEnvMeta.error = err.message || 'ไม่สามารถเชื่อมต่อ Open-Meteo API ได้';
      refreshAllViews();
    }
  } else {
    liveEnvStatus = 'unavailable';
    liveEnvMeta.error = 'ไม่พบชุดข้อมูลขอบเขตจังหวัด (thailand-data.js)';
    refreshAllViews();
  }
}

async function loadEonetEvents() {
  eonetState.status = 'loading';
  try {
    let data = null;
    if (window.location.protocol !== 'file:') {
      const r = await fetch('/api/eonet');
      if (r.ok) data = await r.json();
    }
    if (!data) {
      const r = await fetch('https://eonet.gsfc.nasa.gov/api/v3/events?status=open&limit=100');
      if (!r.ok) throw new Error('NASA EONET HTTP ' + r.status);
      const raw = await r.json();
      const th = [], sea = [];
      (raw.events || []).forEach(ev => {
        const geoms = ev.geometry || [];
        if (!geoms.length) return;
        const g = geoms[geoms.length - 1];
        if (g.type !== 'Point' || !g.coordinates || g.coordinates.length < 2) return;
        const [lng, lat] = g.coordinates;
        const item = {
          id: ev.id, title: ev.title,
          categories: (ev.categories || []).map(c => c.title),
          date: g.date, lat, lng, link: ev.link
        };
        if (lat >= 5.5 && lat <= 20.5 && lng >= 97.3 && lng <= 105.7) th.push(item);
        if (lat >= -10 && lat <= 28 && lng >= 90 && lng <= 130) sea.push(item);
      });
      data = { available: true, global_open_count: (raw.events || []).length, thailand_events: th, sea_events: sea };
    }
    eonetState = {
      status: 'ready',
      thailand_events: data.thailand_events || [],
      sea_events: data.sea_events || [],
      global_open_count: data.global_open_count || 0,
      error: null
    };
  } catch (err) {
    eonetState = { status: 'unavailable', thailand_events: [], sea_events: [], global_open_count: 0, error: err.message };
  }
  if (activeSubcategoryId === 'nasa_eonet') {
    updateOverlayLayers('nasa_eonet');
    renderDefaultView();
  }
}

function refreshAllViews() {
  if (provinceLayerGroup) provinceLayerGroup.setStyle(getProvinceStyle);
  updateStatusBar();
  if (selectedProvince) {
    const p = selectedProvince;
    let targetLayer = null;
    if (provinceLayerGroup) {
      provinceLayerGroup.eachLayer(l => { if (l.feature?.properties.name === p.name) targetLayer = l; });
    }
    selectProvince(p, targetLayer, true);
  } else {
    renderDefaultView();
  }
}

function getLiveMetrics(provinceName) {
  return liveProvinceData[provinceName] || null;
}

// ═══════════════════════════════════════════════════════
//  RADAR TILE LAYER (RainViewer, maxNativeZoom: 7)
// ═══════════════════════════════════════════════════════
function initRainViewerRadar() {
  fetch('https://api.rainviewer.com/public/weather-maps.json')
    .then(r => r.json())
    .then(data => {
      radarHost = data.host || 'https://tilecache.rainviewer.com';
      if (data.radar?.past?.length) {
        radarFrames = data.radar.past;
        currentFrameIndex = radarFrames.length - 1;
        const slider = document.getElementById('radar-slider');
        if (slider) { slider.max = radarFrames.length - 1; slider.value = currentFrameIndex; }
        if (isRadarActive) updateRadarFrame();
      }
    })
    .catch(() => console.warn('RainViewer feed unavailable'));
}

function updateRadarFrame() {
  if (!radarFrames.length || !isRadarActive) return;
  const frame = radarFrames[currentFrameIndex];
  const tileUrl = `${radarHost}${frame.path}/256/{z}/{x}/{y}/2/1_1.png`;

  if (radarTileLayer) map.removeLayer(radarTileLayer);

  radarTileLayer = L.tileLayer(tileUrl, {
    pane: 'radarPane',
    opacity: 0.82,
    maxZoom: 19,
    maxNativeZoom: 7,
    tileSize: 256
  }).addTo(map);

  const d = new Date(frame.time * 1000);
  const t = d.toLocaleTimeString('th-TH', { hour:'2-digit', minute:'2-digit' }) + ' น.';
  const lbl = document.getElementById('radar-time-label');
  const ctr = document.getElementById('frame-counter');
  if (lbl) lbl.textContent = t;
  if (ctr) ctr.textContent = `${currentFrameIndex+1}/${radarFrames.length}`;
}

function toggleRadarQuick() {
  if (activeSubcategoryId === 'rain_radar') {
    isRadarActive = !isRadarActive;
  } else {
    selectSubcategory('risks', 'rain_radar');
    isRadarActive = true;
  }
  updateRadarButtonState();
}

function updateRadarButtonState() {
  const btn = document.getElementById('btn-radar');
  const dot = document.getElementById('radar-dot');
  if (isRadarActive) {
    btn.style.background = 'rgba(56,189,248,0.15)'; btn.style.color = '#38bdf8';
    dot.style.background = '#34d399'; dot.style.animation = 'ping 1.2s ease-in-out infinite';
    updateRadarFrame();
  } else {
    btn.style.background = 'transparent'; btn.style.color = '#94a3b8';
    dot.style.background = '#64748b'; dot.style.animation = 'none';
    if (radarTileLayer) map.removeLayer(radarTileLayer);
  }
}

function changeRadarFrame(idx) {
  currentFrameIndex = parseInt(idx);
  updateRadarFrame();
}

function toggleRadarAnimation() {
  const icon = document.getElementById('play-icon');
  const text = document.getElementById('play-text');
  if (radarPlayTimer) {
    clearInterval(radarPlayTimer);
    radarPlayTimer = null;
    if (icon) icon.textContent = '▶';
    if (text) text.textContent = 'เล่น';
  } else {
    if (!isRadarActive) { isRadarActive = true; updateRadarButtonState(); }
    if (icon) icon.textContent = '⏸';
    if (text) text.textContent = 'หยุด';
    radarPlayTimer = setInterval(() => {
      currentFrameIndex = (currentFrameIndex + 1) % radarFrames.length;
      const s = document.getElementById('radar-slider');
      if (s) s.value = currentFrameIndex;
      updateRadarFrame();
    }, 750);
  }
}

// ═══════════════════════════════════════════════════════
//  DYNAMIC CHOROPLETH COLOR ENGINE (REAL DATA ONLY)
// ═══════════════════════════════════════════════════════
function getLayerColor(p) {
  const sub = activeSubcategoryId;

  // Satellite / Static / Unavailable layers keep clean transparent or neutral tint
  if (sub === 'nasa_ndvi' || sub === 'nasa_lst' || sub === 'nasa_truecolor' || sub === 'rain_radar' || sub === 'nasa_eonet' || sub === 'dams_rivers') {
    return '#38bdf8';
  }
  if (sub === 'water_stations') {
    return '#64748b';
  }

  const m = getLiveMetrics(p.name);
  if (!m) return '#475569'; // Loading or unavailable

  if (sub === 'pm25' && m.pm25 !== null) {
    if (m.pm25 <= 15)   return '#22c55e';
    if (m.pm25 <= 25)   return '#84cc16';
    if (m.pm25 <= 37.5) return '#eab308';
    if (m.pm25 <= 75)   return '#f97316';
    return '#dc2626';
  }
  if (sub === 'pm10' && m.pm10 !== null) {
    if (m.pm10 <= 50) return '#22c55e';
    if (m.pm10 <= 80) return '#eab308';
    return '#dc2626';
  }
  if (sub === 'aqi' && m.aqi !== null) {
    if (m.aqi <= 50)  return '#22c55e';
    if (m.aqi <= 100) return '#eab308';
    if (m.aqi <= 150) return '#f97316';
    return '#dc2626';
  }
  if ((sub === 'water_balance' || sub === 'drought_deficit') && m.water_balance_7d !== null) {
    if (m.water_balance_7d > 0)    return '#06b6d4';
    if (m.water_balance_7d >= -25) return '#22c55e';
    return '#f97316';
  }
  if (sub === 'soil_moisture' && m.soil_moisture !== null) {
    if (m.soil_moisture >= 0.30) return '#06b6d4';
    if (m.soil_moisture >= 0.18) return '#22c55e';
    return '#f97316';
  }
  if (sub === 'surface_temp' && (m.soil_temp_0cm !== null || m.temp_2m !== null)) {
    const t = m.soil_temp_0cm ?? m.temp_2m;
    if (t < 26.0)  return '#06b6d4';
    if (t <= 32.0) return '#eab308';
    return '#ef4444';
  }
  return '#475569';
}

function getProvinceStyle(feature) {
  const p = feature.properties;
  const color = getLayerColor(p);
  const isSatelliteTileLayer = ['nasa_ndvi', 'nasa_lst', 'nasa_truecolor', 'rain_radar'].includes(activeSubcategoryId);

  let fillOpacity = isSatelliteTileLayer ? 0.04 : 0.28;
  let strokeColor = isSatelliteTileLayer ? 'rgba(255,255,255,0.45)' : 'rgba(255,255,255,0.65)';
  let strokeWidth = 0.9;

  if (activeFilter !== 'all') {
    const isMatch = checkFilterMatch(p, activeFilter);
    if (isMatch) {
      fillOpacity = 0.58;
      strokeColor = '#ffffff';
      strokeWidth = 2.0;
    } else {
      fillOpacity = 0.04;
      strokeColor = 'rgba(255,255,255,0.08)';
    }
  }

  return {
    fillColor: color,
    fillOpacity,
    color: strokeColor,
    weight: strokeWidth,
    className: 'province-path'
  };
}

function checkFilterMatch(p, fId) {
  if (fId === 'all') return true;
  const m = getLiveMetrics(p.name);
  if (!m) return false;
  const sub = activeSubcategoryId;

  if (sub === 'pm25' && m.pm25 !== null) {
    if (fId === 'good') return m.pm25 <= 25;
    if (fId === 'moderate') return m.pm25 > 25 && m.pm25 <= 37.5;
    if (fId === 'high') return m.pm25 > 37.5 && m.pm25 <= 75;
    if (fId === 'critical') return m.pm25 > 75;
  }
  if (sub === 'pm10' && m.pm10 !== null) {
    if (fId === 'good') return m.pm10 <= 50;
    if (fId === 'moderate') return m.pm10 > 50 && m.pm10 <= 80;
    if (fId === 'critical') return m.pm10 > 80;
  }
  if (sub === 'aqi' && m.aqi !== null) {
    if (fId === 'good') return m.aqi <= 50;
    if (fId === 'moderate') return m.aqi > 50 && m.aqi <= 100;
    if (fId === 'high') return m.aqi > 100 && m.aqi <= 150;
    if (fId === 'critical') return m.aqi > 150;
  }
  if ((sub === 'water_balance' || sub === 'drought_deficit') && m.water_balance_7d !== null) {
    if (fId === 'surplus' || fId === 'safe') return m.water_balance_7d > 0;
    if (fId === 'balanced' || fId === 'moderate') return m.water_balance_7d >= -25 && m.water_balance_7d <= 0;
    if (fId === 'deficit') return m.water_balance_7d < -25;
  }
  if (sub === 'soil_moisture' && m.soil_moisture !== null) {
    if (fId === 'wet') return m.soil_moisture >= 0.30;
    if (fId === 'normal') return m.soil_moisture >= 0.18 && m.soil_moisture < 0.30;
    if (fId === 'dry') return m.soil_moisture < 0.18;
  }
  if (sub === 'surface_temp') {
    const t = m.soil_temp_0cm ?? m.temp_2m;
    if (t === null) return false;
    if (fId === 'cool') return t < 26.0;
    if (fId === 'warm') return t >= 26.0 && t <= 32.0;
    if (fId === 'hot') return t > 32.0;
  }
  return true;
}

// ═══════════════════════════════════════════════════════
//  EXPANDABLE ACCORDION NAVIGATION
// ═══════════════════════════════════════════════════════
function getActiveCategory() {
  return CATEGORIES.find(c => c.id === activeCategoryId) || CATEGORIES[0];
}
function getActiveSubcategory() {
  const cat = getActiveCategory();
  return cat.subcategories.find(s => s.id === activeSubcategoryId) || cat.subcategories[0];
}

function getBadgeClass(currency) {
  if (currency === 'realtime') return 'badge-realtime';
  if (currency === 'periodic') return 'badge-periodic';
  if (currency === 'unavailable') return 'badge-unavailable';
  return 'badge-historical';
}

function renderDropdownMenu() {
  const container = document.getElementById('accordion-body');
  if (!container) return;

  container.innerHTML = CATEGORIES.map(cat => {
    const isExpanded = expandedCategoryId === cat.id;
    const hasActiveSub = activeCategoryId === cat.id;

    return `
      <div style="margin-bottom:4px;border-radius:12px;overflow:hidden;border:1px solid ${hasActiveSub ? 'rgba(56,189,248,0.25)' : 'rgba(255,255,255,0.05)'};background:${hasActiveSub ? 'rgba(255,255,255,0.02)' : 'transparent'};">
        <button class="category-accordion-btn ${isExpanded ? 'open' : ''}" onclick="toggleCategory('${cat.id}')">
          <div style="display:flex;align-items:center;gap:8px;">
            <span style="font-size:15px;">${cat.icon}</span>
            <span>${cat.name}</span>
          </div>
          <div style="display:flex;align-items:center;gap:8px;">
            <span style="font-size:10px;color:#94a3b8;font-weight:500;">${cat.subcategories.length} หัวข้อ</span>
            <span style="font-size:11px;color:#94a3b8;transform:rotate(${isExpanded ? '180deg' : '0deg'});transition:transform 0.2s;">▼</span>
          </div>
        </button>

        ${isExpanded ? `
          <div style="padding:4px 8px 8px 8px;background:rgba(0,0,0,0.2);">
            ${cat.subcategories.map(sub => {
              const isActive = activeSubcategoryId === sub.id;
              const badgeClass = getBadgeClass(sub.currency);

              return `
                <button class="sub-item-btn ${isActive ? 'active' : ''}" onclick="selectSubcategory('${cat.id}', '${sub.id}')">
                  <div style="display:flex;align-items:center;gap:7px;min-width:0;">
                    <span style="font-size:13px;flex-shrink:0;">${sub.icon}</span>
                    <span style="white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">${sub.name}</span>
                  </div>
                  <span class="${badgeClass}">${sub.currencyLabel}</span>
                </button>
              `;
            }).join('')}
          </div>
        ` : ''}
      </div>
    `;
  }).join('');
}

function toggleCategory(catId) {
  expandedCategoryId = (expandedCategoryId === catId) ? null : catId;
  renderDropdownMenu();
}

function toggleMenuCollapse() {
  const body = document.getElementById('accordion-body');
  const chevron = document.getElementById('collapse-chevron');
  const timeline = document.getElementById('radar-timeline');

  isMenuCollapsed = !isMenuCollapsed;
  if (isMenuCollapsed) {
    body.style.display = 'none';
    if (timeline) timeline.style.display = 'none';
    chevron.textContent = '▼';
  } else {
    body.style.display = 'block';
    if (activeSubcategoryId === 'rain_radar') timeline.style.display = 'block';
    chevron.textContent = '▲';
  }
}

function selectSubcategory(catId, subId) {
  activeCategoryId = catId;
  activeSubcategoryId = subId;
  activeFilter = 'all';

  const cat = getActiveCategory();
  const sub = getActiveSubcategory();

  document.getElementById('active-cat-name').textContent = cat.name;
  document.getElementById('active-sub-name').textContent = sub.name;
  document.getElementById('active-icon-box').textContent = sub.icon;

  const badgeEl = document.getElementById('active-currency-badge');
  badgeEl.className = getBadgeClass(sub.currency);
  badgeEl.textContent = sub.currencyLabel;

  document.getElementById('agency-label').textContent = sub.source;

  const timeline = document.getElementById('radar-timeline');
  if (subId === 'rain_radar') {
    timeline.style.display = isMenuCollapsed ? 'none' : 'block';
    if (!isRadarActive) {
      isRadarActive = true;
      updateRadarButtonState();
    }
  } else {
    timeline.style.display = 'none';
  }

  updateOverlayLayers(subId);
  renderDropdownMenu();
  buildFilterBar(sub);

  if (provinceLayerGroup) provinceLayerGroup.setStyle(getProvinceStyle);
  updateStatusBar();
  renderDefaultView();
}

function buildFilterBar(sub) {
  const bar = document.getElementById('filter-bar');
  if (!bar) return;

  bar.innerHTML = sub.filters.map(f => `
    <button id="fpill-${f.id}" onclick="setFilter('${f.id}')"
      style="display:flex;align-items:center;gap:6px;padding:5px 11px;border-radius:9px;border:1px solid rgba(255,255,255,0.08);background:rgba(8,15,32,0.9);backdrop-filter:blur(14px);color:#94a3b8;font-size:11px;font-weight:600;cursor:pointer;transition:all 0.15s;white-space:nowrap;${f.id==='all'?'color:#38bdf8;border-color:rgba(56,189,248,0.35);':''}"
      class="filter-pill">
      <span style="width:7px;height:7px;border-radius:50%;background:${f.color};flex-shrink:0;"></span>
      ${f.label}
    </button>
  `).join('');
}

function setFilter(id) {
  activeFilter = id;
  const sub = getActiveSubcategory();

  sub.filters.forEach(f => {
    const el = document.getElementById('fpill-' + f.id);
    if (!el) return;
    const isActive = f.id === id;
    el.style.color = isActive ? '#38bdf8' : '#94a3b8';
    el.style.borderColor = isActive ? 'rgba(56,189,248,0.45)' : 'rgba(255,255,255,0.08)';
    el.style.background = isActive ? 'rgba(56,189,248,0.15)' : 'rgba(8,15,32,0.9)';
  });

  if (provinceLayerGroup) provinceLayerGroup.setStyle(getProvinceStyle);
  updateStatusBar();
  renderDefaultView();
}

function updateStatusBar() {
  const sub = getActiveSubcategory();
  const f = sub.filters.find(x => x.id === activeFilter);
  const lbl = f ? f.label : 'ทั้งหมด';
  const statusSuffix = liveEnvStatus === 'loading' ? ' (กำลังดึงข้อมูลจริง...)' : (liveEnvStatus === 'unavailable' ? ' (ไม่สามารถเชื่อมต่อ API)' : '');
  document.getElementById('status-text').textContent = `${sub.name} — ${lbl}${statusSuffix}`;

  let count = 77;
  if (typeof THAILAND_PROVINCES_GEOJSON !== 'undefined' && activeFilter !== 'all') {
    count = THAILAND_PROVINCES_GEOJSON.features.filter(ft => checkFilterMatch(ft.properties, activeFilter)).length;
  }
  document.getElementById('status-count').textContent = `${count}/77`;
}

// ═══════════════════════════════════════════════════════
//  SPECIAL OVERLAYS (NASA GIBS SATELLITE, DAMS/RIVERS, EONET)
// ═══════════════════════════════════════════════════════
function updateOverlayLayers(subId) {
  if (damLayerGroup) map.removeLayer(damLayerGroup);
  if (riverLayerGroup) map.removeLayer(riverLayerGroup);
  if (eonetLayerGroup) map.removeLayer(eonetLayerGroup);
  if (gibsTileLayer) { map.removeLayer(gibsTileLayer); gibsTileLayer = null; }

  // 1. NASA GIBS Satellite Raster Layers (Real MODIS Terra Imagery)
  if (subId === 'nasa_ndvi') {
    gibsTileLayer = L.tileLayer(
      'https://gibs.earthdata.nasa.gov/wmts/epsg3857/best/MODIS_Terra_NDVI_8Day/default/default/GoogleMapsCompatible_Level9/{z}/{y}/{x}.png',
      { pane: 'gibsPane', maxZoom: 16, maxNativeZoom: 9, opacity: 0.78, attribution: 'NASA Earthdata GIBS MODIS NDVI' }
    ).addTo(map);
  } else if (subId === 'nasa_lst') {
    gibsTileLayer = L.tileLayer(
      'https://gibs.earthdata.nasa.gov/wmts/epsg3857/best/MODIS_Terra_L3_Land_Surface_Temp_Daily_Day/default/default/GoogleMapsCompatible_Level7/{z}/{y}/{x}.png',
      { pane: 'gibsPane', maxZoom: 16, maxNativeZoom: 7, opacity: 0.80, attribution: 'NASA Earthdata GIBS MODIS LST' }
    ).addTo(map);
  } else if (subId === 'nasa_truecolor') {
    gibsTileLayer = L.tileLayer(
      'https://gibs.earthdata.nasa.gov/wmts/epsg3857/best/MODIS_Terra_CorrectedReflectance_TrueColor/default/default/GoogleMapsCompatible_Level9/{z}/{y}/{x}.jpg',
      { pane: 'gibsPane', maxZoom: 16, maxNativeZoom: 9, opacity: 0.92, attribution: 'NASA Earthdata GIBS MODIS TrueColor' }
    ).addTo(map);
  }

  // 2. 35 Major Dams & Major Rivers (Geographic Reference Only — No Fake Storage %)
  if (subId === 'dams_rivers') {
    riverLayerGroup = L.layerGroup();
    THAILAND_RIVERS.forEach(r => {
      const pl = L.polyline(r.coords, {
        color: '#38bdf8', weight: 3.5, opacity: 0.85, pane: 'riverPane'
      });
      pl.bindTooltip(`<b>${r.name}</b> (${r.name_en})`, { sticky: true });
      riverLayerGroup.addLayer(pl);
    });
    riverLayerGroup.addTo(map);

    damLayerGroup = L.layerGroup();
    THAILAND_35_DAMS.forEach(d => {
      const pinHtml = `<div class="dam-marker-pin" title="${d.name}">🏞️</div>`;
      const icon = L.divIcon({ html: pinHtml, className: '', iconSize: [24, 24], iconAnchor: [12, 12] });
      const m = L.marker([d.lat, d.lng], { icon, pane: 'markerPane' });
      m.bindPopup(`
        <div style="font-family:Inter,sans-serif;padding:6px 2px;max-width:250px;">
          <div style="font-weight:700;font-size:14px;color:#0f172a;">${d.name}</div>
          <div style="font-size:11px;color:#64748b;">${d.name_en} · จ.${d.province}</div>
          <div style="margin-top:8px;background:#f0f9ff;padding:6px 8px;border-radius:6px;font-size:11px;">
            ความจุออกแบบ: <strong>${d.capacityMCM.toLocaleString()} ล้าน ลบ.ม. (MCM)</strong><br>
            ประเภท: <strong>${d.type}</strong>
          </div>
          <div style="margin-top:6px;background:#f8fafc;border:1px solid #e2e8f0;padding:6px 8px;border-radius:6px;font-size:10px;color:#475569;">
            ⚪ ปริมาณน้ำรายวัน (%): ยังไม่เชื่อมต่อ RID SWOC API (ไม่มีการจำลองตัวเลข)
          </div>
        </div>
      `);
      damLayerGroup.addLayer(m);
    });
    damLayerGroup.addTo(map);
  }

  // 3. NASA EONET Live Natural Hazard Events
  if (subId === 'nasa_eonet') {
    eonetLayerGroup = L.layerGroup();
    const eventsToPlot = eonetState.thailand_events.length ? eonetState.thailand_events : eonetState.sea_events;
    eventsToPlot.forEach(ev => {
      const pinHtml = `<div class="hotspot-marker-pin" title="${ev.title}"></div>`;
      const icon = L.divIcon({ html: pinHtml, className: '', iconSize: [16, 16], iconAnchor: [8, 8] });
      const m = L.marker([ev.lat, ev.lng], { icon, pane: 'markerPane' });
      m.bindPopup(`
        <div style="font-family:Inter,sans-serif;padding:6px 2px;max-width:250px;">
          <div style="font-weight:700;font-size:13px;color:#dc2626;">⚠️ ${ev.title}</div>
          <div style="font-size:11px;color:#64748b;margin:4px 0;">หมวดหมู่: <strong>${(ev.categories||[]).join(', ')}</strong></div>
          <div style="font-size:11px;color:#334155;">วันที่ตรวจพบ: ${ev.date ? ev.date.slice(0,10) : 'N/A'}</div>
          <div style="font-size:10px;color:#94a3b8;margin-top:6px;">ที่มา: NASA EONET v3 Open API</div>
        </div>
      `);
      eonetLayerGroup.addLayer(m);
    });
    eonetLayerGroup.addTo(map);
  }
}

// ═══════════════════════════════════════════════════════
//  GEOJSON PROVINCES, BORDER & MASK
// ═══════════════════════════════════════════════════════
function loadThailandMask() {
  if (maskLayer) map.removeLayer(maskLayer);
  if (typeof THAILAND_MASK_GEOJSON !== 'undefined') {
    maskLayer = L.geoJSON(THAILAND_MASK_GEOJSON, {
      pane: 'maskPane',
      style: { fillColor: '#060e1c', fillOpacity: 0.92, fillRule: 'evenodd', stroke: false, weight: 0 },
      interactive: false
    }).addTo(map);
  }
}

function loadThailandBorder() {
  if (nationalBorderLayer) map.removeLayer(nationalBorderLayer);
  if (typeof THAILAND_BORDER_GEOJSON !== 'undefined') {
    nationalBorderLayer = L.geoJSON(THAILAND_BORDER_GEOJSON, {
      pane: 'borderPane',
      style: { color: '#ffffff', weight: 2.0, opacity: 0.92, fill: false, className: 'thailand-national-outline' },
      interactive: false
    }).addTo(map);
  }
}

function loadThailandProvinces() {
  if (provinceLayerGroup) map.removeLayer(provinceLayerGroup);
  if (typeof THAILAND_PROVINCES_GEOJSON !== 'undefined') {
    provinceLayerGroup = L.geoJSON(THAILAND_PROVINCES_GEOJSON, {
      pane: 'provincePane',
      style: getProvinceStyle,
      onEachFeature: onEachProvince
    }).addTo(map);
  }
}

function onEachProvince(feature, layer) {
  const p = feature.properties;

  layer.bindTooltip(() => {
    const m = getLiveMetrics(p.name);
    let metricText = liveEnvStatus === 'loading' ? '⏳ กำลังโหลดข้อมูลจริง...' : '⚪ ไม่มีข้อมูล';
    if (m) {
      if (activeSubcategoryId === 'pm25') metricText = `🌫️ PM2.5: <b>${m.pm25 ?? 'N/A'}</b> µg/m³`;
      else if (activeSubcategoryId === 'pm10') metricText = `🌪️ PM10: <b>${m.pm10 ?? 'N/A'}</b> µg/m³`;
      else if (activeSubcategoryId === 'aqi') metricText = `🫁 US AQI: <b>${m.aqi ?? 'N/A'}</b>`;
      else if (activeSubcategoryId === 'water_balance' || activeSubcategoryId === 'drought_deficit')
        metricText = `💧 สมดุลน้ำ 7 วัน: <b>${m.water_balance_7d ?? 'N/A'} มม.</b> (ฝน ${m.rain_7d ?? 'N/A'} มม.)`;
      else if (activeSubcategoryId === 'soil_moisture')
        metricText = `🪴 ความชื้นดิน: <b>${m.soil_moisture ?? 'N/A'}</b> m³/m³`;
      else if (activeSubcategoryId === 'surface_temp')
        metricText = `🌡️ ผิวดิน: <b>${m.soil_temp_0cm ?? 'N/A'}°C</b> (อากาศ ${m.temp_2m ?? 'N/A'}°C)`;
      else if (activeSubcategoryId === 'water_stations')
        metricText = `⚪ ยังไม่เชื่อมต่อสถานีคุณภาพน้ำ`;
      else
        metricText = `🌡️ ${m.temp_2m ?? 'N/A'}°C · PM2.5: ${m.pm25 ?? 'N/A'} µg/m³`;
    }

    return `
      <div style="font-family:Inter,sans-serif;padding:4px 2px;">
        <div style="font-weight:700;font-size:13px;color:#0f172a;">${p.name_th}</div>
        <div style="font-size:11px;color:#64748b;">${p.name} · ${p.region}</div>
        <div style="margin-top:5px;font-size:11px;color:#0369a1;">
          ${metricText}
        </div>
      </div>
    `;
  }, { sticky: true, opacity: 0.97 });

  layer.on({
    mouseover: e => {
      e.target.setStyle({ weight: 2.5, color: '#facc15', fillOpacity: 0.60 });
      e.target.bringToFront();
    },
    mouseout: e => {
      if (provinceLayerGroup) provinceLayerGroup.resetStyle(e.target);
    },
    click: () => selectProvince(p, layer)
  });
}

// ═══════════════════════════════════════════════════════
//  SIDEBAR CONTENT & TRANSPARENCY UI
// ═══════════════════════════════════════════════════════
function renderDefaultView() {
  selectedProvince = null;
  const content = document.getElementById('sidebar-content');
  if (!content) return;

  const sub = getActiveSubcategory();
  const cat = getActiveCategory();

  let list = [];
  if (typeof THAILAND_PROVINCES_GEOJSON !== 'undefined') {
    list = THAILAND_PROVINCES_GEOJSON.features.map(f => f.properties).filter(p => checkFilterMatch(p, activeFilter));
  }

  const avgNum = arr => {
    const valid = arr.filter(v => typeof v === 'number' && !isNaN(v));
    return valid.length ? Math.round((valid.reduce((a,b)=>a+b,0)/valid.length)*10)/10 : null;
  };

  const metricsList = list.map(p => getLiveMetrics(p.name)).filter(Boolean);
  const avgPM25 = avgNum(metricsList.map(m => m.pm25));
  const avgAQI = avgNum(metricsList.map(m => m.aqi));
  const avgPM10 = avgNum(metricsList.map(m => m.pm10));
  const avgTemp = avgNum(metricsList.map(m => m.temp_2m));
  const avgSoilT = avgNum(metricsList.map(m => m.soil_temp_0cm));
  const avgRain7d = avgNum(metricsList.map(m => m.rain_7d));
  const avgWB7d = avgNum(metricsList.map(m => m.water_balance_7d));
  const avgSoilM = avgNum(metricsList.map(m => m.soil_moisture));

  let stat1 = { label: 'PM 2.5 เฉลี่ย', val: avgPM25 ?? '—', unit: 'µg/m³', color: '#06b6d4' };
  let stat2 = { label: 'US AQI เฉลี่ย', val: avgAQI !== null ? Math.round(avgAQI) : '—', unit: 'AQI', color: '#f59e0b' };
  let stat3 = { label: 'อุณหภูมิเฉลี่ย', val: avgTemp ?? '—', unit: '°C', color: '#10b981' };

  if (cat.id === 'air') {
    stat1 = { label: 'PM 2.5 เฉลี่ย', val: avgPM25 ?? '—', unit: 'µg/m³', color: '#06b6d4' };
    stat2 = { label: 'US AQI เฉลี่ย', val: avgAQI !== null ? Math.round(avgAQI) : '—', unit: 'AQI', color: '#f59e0b' };
    stat3 = { label: 'PM 10 เฉลี่ย', val: avgPM10 ?? '—', unit: 'µg/m³', color: '#38bdf8' };
  } else if (cat.id === 'water_resources' || sub.id === 'drought_deficit') {
    stat1 = { label: 'ฝนสะสม 7 วัน', val: avgRain7d ?? '—', unit: 'มม.', color: '#06b6d4' };
    stat2 = { label: 'สมดุลน้ำ 7 วัน', val: avgWB7d ?? '—', unit: 'มม.', color: '#3b82f6' };
    stat3 = { label: 'ความชื้นดิน', val: avgSoilM ?? '—', unit: 'm³/m³', color: '#34d399' };
  } else if (cat.id === 'land') {
    stat1 = { label: 'อุณหภูมิอากาศ', val: avgTemp ?? '—', unit: '°C', color: '#f59e0b' };
    stat2 = { label: 'อุณหภูมิผิวดิน', val: avgSoilT ?? '—', unit: '°C', color: '#ef4444' };
    stat3 = { label: 'ฝนสะสม 7 วัน', val: avgRain7d ?? '—', unit: 'มม.', color: '#34d399' };
  }

  const timeInfo = (cat.id === 'air') ? liveEnvMeta.aq_time : liveEnvMeta.wx_time;

  content.innerHTML = `
    <!-- Active Layer Overview & Transparency Card -->
    <div style="background:linear-gradient(135deg,#0f172a,#0c1a2e);border-radius:16px;padding:16px;margin-bottom:14px;border:1px solid rgba(255,255,255,0.08);box-shadow:0 4px 20px rgba(0,0,0,0.15);">
      <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:8px;gap:6px;">
        <div style="font-size:11px;text-transform:uppercase;letter-spacing:0.06em;color:#38bdf8;font-weight:700;">${cat.name} · ${sub.name}</div>
        <span class="${getBadgeClass(sub.currency)}">${sub.currencyLabel}</span>
      </div>
      <p style="font-size:11px;color:#cbd5e1;line-height:1.5;margin:0 0 10px 0;">${sub.description}</p>
      
      <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;text-align:center;margin-bottom:10px;">
        <div style="background:rgba(255,255,255,0.05);border-radius:10px;padding:10px;">
          <div style="font-size:10px;color:#94a3b8;">${stat1.label}</div>
          <div style="font-size:16px;font-weight:700;color:${stat1.color};margin:2px 0;">${stat1.val}<span style="font-size:9px;font-weight:400;margin-left:2px;">${stat1.unit}</span></div>
        </div>
        <div style="background:rgba(255,255,255,0.05);border-radius:10px;padding:10px;">
          <div style="font-size:10px;color:#94a3b8;">${stat2.label}</div>
          <div style="font-size:16px;font-weight:700;color:${stat2.color};margin:2px 0;">${stat2.val}<span style="font-size:9px;font-weight:400;margin-left:2px;">${stat2.unit}</span></div>
        </div>
        <div style="background:rgba(255,255,255,0.05);border-radius:10px;padding:10px;">
          <div style="font-size:10px;color:#94a3b8;">${stat3.label}</div>
          <div style="font-size:16px;font-weight:700;color:${stat3.color};margin:2px 0;">${stat3.val}<span style="font-size:9px;font-weight:400;margin-left:2px;">${stat3.unit}</span></div>
        </div>
      </div>

      <div style="background:rgba(255,255,255,0.04);border-radius:10px;padding:8px 10px;font-size:10px;color:#94a3b8;line-height:1.5;">
        <div><strong>แหล่งที่มา:</strong> ${sub.source}</div>
        <div><strong>ความละเอียด:</strong> ${sub.resolution} ${timeInfo ? '· <strong>เวลาข้อมูล:</strong> ' + timeInfo.replace('T', ' ') : ''}</div>
        <div><strong>ข้อจำกัด:</strong> ${sub.limitations}</div>
      </div>
    </div>

    ${liveEnvStatus === 'unavailable' ? `
      <div style="background:#fef2f2;border:1px solid #fecaca;border-radius:12px;padding:12px;margin-bottom:12px;font-size:11px;color:#991b1b;">
        <strong>⚠️ ไม่สามารถเชื่อมต่อข้อมูลสดได้:</strong> ${liveEnvMeta.error || 'ขาดการเชื่อมต่ออินเทอร์เน็ต'}<br>
        <span style="color:#b91c1c;">ระบบจะไม่สร้างตัวเลขปลอมทดแทน</span>
        <button onclick="loadLiveEnvironmentData()" style="margin-top:8px;padding:5px 12px;background:#dc2626;color:#fff;border:none;border-radius:6px;font-size:11px;font-weight:600;cursor:pointer;display:block;">ลองเชื่อมต่อใหม่</button>
      </div>
    ` : ''}

    ${sub.id === 'water_stations' ? `
      <div style="background:#f8fafc;border:1px solid #cbd5e1;border-radius:12px;padding:14px;margin-bottom:12px;font-size:12px;color:#334155;line-height:1.6;">
        <strong>⚪ ยังไม่มีข้อมูลสถานีตรวจวัดคุณภาพน้ำสด</strong><br>
        ข้อมูลคุณภาพน้ำรายสถานี (pH, DO, ความขุ่น) จากกรมควบคุมมลพิษ (PCD) และ กทม. ยังไม่มี API สาธารณะแบบเปิด ระบบจึงแสดงสถานะ "ไม่พร้อมใช้งาน" แทนการแสดงค่าจำลอง
      </div>
    ` : ''}

    ${sub.id === 'dams_rivers' ? `
      <div style="background:#f0f9ff;border:1px solid #bae6fd;border-radius:12px;padding:12px;margin-bottom:12px;font-size:11px;color:#0369a1;">
        <strong>🏞️ อ้างอิงตำแหน่งเขื่อนหลัก 35 แห่งและแม่น้ำ:</strong> คลิกที่หมุดบนแผนที่เพื่อดูพิกัดและความจุออกแบบ (MCM) ของแต่ละเขื่อน (ปริมาณน้ำรายวัน % ไม่ได้จำลองเนื่องจากต้องใช้ RID SWOC Feed)
      </div>
    ` : ''}

    ${sub.id === 'nasa_eonet' ? `
      <div style="background:#fef2f2;border:1px solid #fecaca;border-radius:12px;padding:12px;margin-bottom:12px;font-size:11px;color:#991b1b;">
        <strong>🌋 NASA EONET v3 Live Events:</strong><br>
        ${eonetState.status === 'loading' ? '⏳ กำลังดึงเหตุการณ์ล่าสุดจาก NASA EONET...' :
          eonetState.status === 'unavailable' ? '⚠️ ไม่สามารถเชื่อมต่อ NASA EONET API ได้: ' + eonetState.error :
          `พบเหตุการณ์ในประเทศไทย: <strong>${eonetState.thailand_events.length}</strong> เหตุการณ์ · เอเชียตะวันออกเฉียงใต้: <strong>${eonetState.sea_events.length}</strong> · ทั่วโลกที่เปิดอยู่: <strong>${eonetState.global_open_count}</strong>`
        }
      </div>
    ` : ''}

    <!-- Province list header -->
    <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:8px;">
      <div style="font-size:13px;font-weight:700;color:#0f172a;">${list.length} จังหวัด (ข้อมูลจริงจาก API)</div>
      <div style="font-size:11px;color:#94a3b8;">คลิกเพื่อดูแนวโน้ม 7 วัน</div>
    </div>

    <!-- Province list -->
    <div style="display:flex;flex-direction:column;gap:6px;">
      ${list.map(p => {
        const col = getLayerColor(p);
        const m = getLiveMetrics(p.name);
        let valDisplay = m ? `${m.pm25 ?? '—'} µg` : '—';
        let subText = m ? `${p.region} · 🌡️ ${m.temp_2m ?? '—'}°C` : `${p.region} · รอข้อมูล`;

        if (m) {
          if (activeSubcategoryId === 'pm25') {
            valDisplay = `${m.pm25 ?? '—'} µg`;
            subText = `US AQI: ${m.aqi ?? '—'} · ${p.region}`;
          } else if (activeSubcategoryId === 'pm10') {
            valDisplay = `${m.pm10 ?? '—'} µg`;
            subText = `PM2.5: ${m.pm25 ?? '—'} µg/m³ · ${p.region}`;
          } else if (activeSubcategoryId === 'aqi') {
            valDisplay = `AQI ${m.aqi ?? '—'}`;
            subText = `PM2.5: ${m.pm25 ?? '—'} µg/m³ · ${p.region}`;
          } else if (activeSubcategoryId === 'water_balance' || activeSubcategoryId === 'drought_deficit') {
            valDisplay = `${m.water_balance_7d ?? '—'} มม.`;
            subText = `ฝน 7 วัน: ${m.rain_7d ?? '—'} มม. · ET₀: ${m.et0_7d ?? '—'} มม.`;
          } else if (activeSubcategoryId === 'soil_moisture') {
            valDisplay = `${m.soil_moisture ?? '—'} m³/m³`;
            subText = `ฝน 7 วัน: ${m.rain_7d ?? '—'} มม. · ${p.region}`;
          } else if (activeSubcategoryId === 'surface_temp') {
            valDisplay = `${m.soil_temp_0cm ?? '—'}°C`;
            subText = `อากาศ: ${m.temp_2m ?? '—'}°C · สูงสุดเฉลี่ย 7 วัน: ${m.tmax_avg_7d ?? '—'}°C`;
          }
        }

        return `
          <div onclick="selectProvinceByName('${p.name}')"
            style="display:flex;align-items:center;justify-content:space-between;padding:10px 12px;background:#fff;border:1px solid #f1f5f9;border-radius:11px;cursor:pointer;transition:all 0.15s;"
            onmouseover="this.style.borderColor='#e0f2fe';this.style.background='#f0f9ff';"
            onmouseout="this.style.borderColor='#f1f5f9';this.style.background='#fff';">
            <div style="display:flex;align-items:center;gap:10px;min-width:0;">
              <div style="width:10px;height:10px;border-radius:50%;background:${col};flex-shrink:0;"></div>
              <div style="min-width:0;">
                <div style="font-size:13px;font-weight:600;color:#0f172a;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">
                  ${p.name_th} <span style="font-size:11px;font-weight:400;color:#94a3b8;">${p.name}</span>
                </div>
                <div style="font-size:11px;color:#64748b;margin-top:1px;">${subText}</div>
              </div>
            </div>
            <div style="font-size:11px;font-weight:700;padding:3px 9px;border-radius:7px;background:${col}18;color:${col};white-space:nowrap;">
              ${valDisplay}
            </div>
          </div>
        `;
      }).join('')}
    </div>
  `;
}

function selectProvince(p, layer, skipZoom = false) {
  selectedProvince = p;

  if (!skipZoom && layer?.getBounds) {
    map.fitBounds(layer.getBounds(), { padding: [50, 50], maxZoom: 12 });
  }

  const sub = getActiveSubcategory();
  const color = getLayerColor(p);
  const content = document.getElementById('sidebar-content');
  const m = getLiveMetrics(p.name);

  let customAdvisory = 'กำลังรอข้อมูลจริงจาก API เพื่อสร้างคำแนะนำ...';
  if (m) {
    if (activeCategoryId === 'air' && m.pm25 !== null) {
      if (m.pm25 > 75) customAdvisory = '🔴 ฝุ่น PM2.5 สูงระดับมีผลกระทบต่อสุขภาพ: ควรลดกิจกรรมกลางแจ้งและสวมหน้ากาก N95';
      else if (m.pm25 > 37.5) customAdvisory = '🟠 เริ่มมีผลต่อสุขภาพ: กลุ่มเสี่ยง เด็ก และผู้สูงอายุควรสวมหน้ากากป้องกันเมื่อออกนอกอาคาร';
      else customAdvisory = '🟢 คุณภาพอากาศอยู่ในเกณฑ์ดี–ปานกลาง สามารถทำกิจกรรมกลางแจ้งได้ตามปกติ';
    } else if (m.water_balance_7d !== null) {
      if (m.water_balance_7d < -25) customAdvisory = '🟠 ขาดดุลน้ำทางอุตุนิยมวิทยาในรอบ 7 วัน (ฝนน้อยกว่าการคายระเหย): เกษตรกรควรวางแผนสำรองน้ำรดพืช';
      else if (m.water_balance_7d > 15) customAdvisory = '🔵 ฝนสะสม 7 วันสูงกว่าการคายระเหย: ติดตามการระบายน้ำในพื้นที่ลุ่มต่ำ';
      else customAdvisory = '🟢 สมดุลน้ำ 7 วันอยู่ในเกณฑ์ปกติ';
    }
  } else if (liveEnvStatus === 'unavailable') {
    customAdvisory = '⚪ ไม่สามารถเชื่อมต่อข้อมูลจริงได้ในขณะนี้';
  }

  content.innerHTML = `
    <button onclick="renderDefaultView()"
      style="display:flex;align-items:center;gap:5px;font-size:12px;color:#64748b;background:none;border:none;cursor:pointer;padding:0;margin-bottom:12px;font-weight:500;">
      ← กลับสู่ภาพรวมประเทศ
    </button>

    <div style="margin-bottom:14px;">
      <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:4px;">
        <div style="display:flex;align-items:center;gap:7px;">
          <div style="width:12px;height:12px;border-radius:50%;background:${color};"></div>
          <span style="font-size:12px;font-weight:700;color:${color};">${p.name_th}</span>
          <span style="font-size:11px;color:#94a3b8;">· ${p.region}</span>
        </div>
        <span class="${getBadgeClass(sub.currency)}">${sub.currencyLabel}</span>
      </div>
      <div style="font-size:24px;font-weight:800;color:#0f172a;">${p.name_th}</div>
      <div style="font-size:12px;color:#64748b;">${p.name} · พิกัด Centroid (${p.lat}, ${p.lng})</div>
    </div>

    <div style="background:linear-gradient(135deg,#0f172a,#0c1a2e);border-radius:16px;padding:16px;margin-bottom:12px;border:1px solid rgba(255,255,255,0.08);">
      <div style="font-size:10px;text-transform:uppercase;letter-spacing:0.08em;color:#38bdf8;font-weight:700;margin-bottom:10px;">
        ค่าตรวจวัดจริงล่าสุด ณ พิกัดจังหวัด
      </div>
      <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;text-align:center;">
        <div style="background:rgba(255,255,255,0.05);border-radius:10px;padding:10px;">
          <div style="font-size:10px;color:#94a3b8;">PM 2.5 สด</div>
          <div style="font-size:16px;font-weight:700;color:#38bdf8;margin:2px 0;">${m?.pm25 ?? '—'}<span style="font-size:9px;font-weight:400;margin-left:2px;">µg</span></div>
          <div style="font-size:9px;color:#64748b;">US AQI: ${m?.aqi ?? '—'}</div>
        </div>
        <div style="background:rgba(255,255,255,0.05);border-radius:10px;padding:10px;">
          <div style="font-size:10px;color:#94a3b8;">ฝนสะสม 7 วัน</div>
          <div style="font-size:16px;font-weight:700;color:#34d399;margin:2px 0;">${m?.rain_7d ?? '—'}<span style="font-size:9px;font-weight:400;margin-left:2px;">มม.</span></div>
          <div style="font-size:9px;color:#64748b;">ET₀: ${m?.et0_7d ?? '—'} มม.</div>
        </div>
        <div style="background:rgba(255,255,255,0.05);border-radius:10px;padding:10px;">
          <div style="font-size:10px;color:#94a3b8;">อุณหภูมิผิวดิน</div>
          <div style="font-size:16px;font-weight:700;color:#fbbf24;margin:2px 0;">${m?.soil_temp_0cm ?? '—'}<span style="font-size:9px;font-weight:400;margin-left:2px;">°C</span></div>
          <div style="font-size:9px;color:#64748b;">อากาศ: ${m?.temp_2m ?? '—'}°C</div>
        </div>
      </div>
    </div>

    <!-- Real 7-Day Trend Chart -->
    <div style="background:#fff;border:1px solid #f1f5f9;border-radius:14px;padding:14px;margin-bottom:12px;">
      <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">
        <div style="font-size:13px;font-weight:700;color:#0f172a;">ข้อมูลจริงย้อนหลัง 7 วัน</div>
        <span id="chart-status" style="font-size:10px;color:#64748b;">⏳ กำลังโหลด...</span>
      </div>
      <div style="height:150px;"><canvas id="provinceChart"></canvas></div>
    </div>

    <div style="padding:14px;border-radius:14px;border:1px solid ${color}35;background:${color}0d;margin-bottom:4px;">
      <div style="font-size:12px;font-weight:700;color:${color};margin-bottom:4px;display:flex;align-items:center;gap:5px;">
        <span>💡</span> คำแนะนำจากข้อมูลจริง
      </div>
      <p style="font-size:12px;color:#374151;line-height:1.6;margin:0;">${customAdvisory}</p>
    </div>
  `;

  loadProvinceHistoryChart(p);
}

function selectProvinceByName(name) {
  if (typeof THAILAND_PROVINCES_GEOJSON === 'undefined') return;
  const feat = THAILAND_PROVINCES_GEOJSON.features.find(f => f.properties.name === name);
  if (!feat) return;
  let targetLayer = null;
  if (provinceLayerGroup) {
    provinceLayerGroup.eachLayer(l => {
      if (l.feature?.properties.name === name) targetLayer = l;
    });
  }
  selectProvince(feat.properties, targetLayer);
}

async function loadProvinceHistoryChart(p) {
  const statusEl = document.getElementById('chart-status');
  const ctx = document.getElementById('provinceChart');
  if (!ctx) return;
  if (currentChart) currentChart.destroy();

  let hist = null;
  try {
    if (window.location.protocol !== 'file:') {
      const r = await fetch(`/api/province/${encodeURIComponent(p.name)}`);
      if (r.ok) hist = await r.json();
    }
    if (!hist || !hist.available) {
      const aqUrl = `https://air-quality-api.open-meteo.com/v1/air-quality?latitude=${p.lat}&longitude=${p.lng}&hourly=pm2_5,pm10&past_days=7&forecast_days=1&timezone=Asia/Bangkok`;
      const wxUrl = `https://api.open-meteo.com/v1/forecast?latitude=${p.lat}&longitude=${p.lng}&daily=precipitation_sum,et0_fao_evapotranspiration&past_days=7&forecast_days=1&timezone=Asia/Bangkok`;
      const [aqR, wxR] = await Promise.all([fetch(aqUrl), fetch(wxUrl)]);
      const [aq, wx] = await Promise.all([aqR.json(), wxR.json()]);

      const dailyAq = {};
      (aq.hourly?.time || []).forEach((ts, i) => {
        const d = ts.slice(0, 10);
        if (!dailyAq[d]) dailyAq[d] = { pm25: [], pm10: [] };
        if (aq.hourly.pm2_5[i] !== null) dailyAq[d].pm25.push(aq.hourly.pm2_5[i]);
        if (aq.hourly.pm10[i] !== null) dailyAq[d].pm10.push(aq.hourly.pm10[i]);
      });
      const days = Object.keys(dailyAq).sort().slice(0, 7);
      const avg = a => a.length ? Math.round((a.reduce((x,y)=>x+y,0)/a.length)*10)/10 : null;

      hist = {
        available: true,
        air_daily: {
          dates: days,
          pm25_avg: days.map(d => avg(dailyAq[d].pm25)),
          pm10_avg: days.map(d => avg(dailyAq[d].pm10))
        },
        weather_daily: {
          dates: (wx.daily?.time || []).slice(0, 7),
          rain_mm: (wx.daily?.precipitation_sum || []).slice(0, 7),
          et0_mm: (wx.daily?.et0_fao_evapotranspiration || []).slice(0, 7)
        }
      };
    }
  } catch (e) {
    if (statusEl) statusEl.textContent = '⚠️ โหลดกราฟไม่สำเร็จ';
    return;
  }

  // Ensure user hasn't navigated away
  if (!selectedProvince || selectedProvince.name !== p.name) return;
  if (statusEl) statusEl.textContent = '✓ ข้อมูลจริง Open-Meteo';

  const isAir = activeCategoryId === 'air';
  const labels = (isAir ? hist.air_daily.dates : hist.weather_daily.dates).map(d => d.slice(5));
  const d1 = isAir ? hist.air_daily.pm25_avg : hist.weather_daily.et0_mm;
  const d2 = isAir ? hist.air_daily.pm10_avg : hist.weather_daily.rain_mm;

  currentChart = new Chart(ctx, {
    type: isAir ? 'line' : 'bar',
    data: {
      labels,
      datasets: [
        {
          label: isAir ? 'PM 2.5 เฉลี่ยวัน (µg/m³)' : 'การคายระเหย ET₀ (มม.)',
          data: d1,
          borderColor: 'rgba(14,165,233,1)',
          backgroundColor: isAir ? 'rgba(14,165,233,0.12)' : 'rgba(249,115,22,0.7)',
          fill: isAir,
          tension: 0.3,
          borderRadius: 4
        },
        {
          label: isAir ? 'PM 10 เฉลี่ยวัน (µg/m³)' : 'ปริมาณฝนจริง (มม.)',
          data: d2,
          borderColor: isAir ? 'rgba(245,158,11,0.9)' : 'rgba(16,185,129,1)',
          backgroundColor: isAir ? 'transparent' : 'rgba(16,185,129,0.7)',
          tension: 0.3,
          borderRadius: 4
        }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: { legend: { labels: { font: { size: 10, family: 'Inter' }, boxWidth: 10 } } },
      scales: {
        y: { beginAtZero: true, ticks: { font: { size: 9 } }, grid: { color: '#f1f5f9' } },
        x: { ticks: { font: { size: 9, family: 'Inter' } }, grid: { display: false } }
      }
    }
  });
}

// ═══════════════════════════════════════════════════════
//  SEARCH & UTILS
// ═══════════════════════════════════════════════════════
function handleSearch(e) {
  if (e.key !== 'Enter') return;
  const q = e.target.value.toLowerCase().trim();
  if (!q) return;

  if (typeof THAILAND_PROVINCES_GEOJSON !== 'undefined') {
    const match = THAILAND_PROVINCES_GEOJSON.features.find(f => {
      const p = f.properties;
      return p.name_th.toLowerCase().includes(q) || p.name.toLowerCase().includes(q);
    });
    if (match) {
      selectProvinceByName(match.properties.name);
      return;
    }
  }
  alert(`ไม่พบข้อมูลสำหรับ "${q}" — โปรดลองค้นหาชื่อจังหวัด เช่น เชียงใหม่, อยุธยา, สุราษฎร์ธานี`);
}

function openLimitationsModal()  { document.getElementById('limitations-modal').style.display = 'flex'; }
function closeLimitationsModal() { document.getElementById('limitations-modal').style.display = 'none'; }
function openCreditModal()       { document.getElementById('credit-modal').style.display = 'flex'; }
function closeCreditModal()      { document.getElementById('credit-modal').style.display = 'none'; }
document.addEventListener('keydown', e => {
  if (e.key === 'Escape') {
    closeLimitationsModal();
    closeCreditModal();
  }
});

// ═══════════════════════════════════════════════════════
//  BOOT
// ═══════════════════════════════════════════════════════
loadThailandMask();
loadThailandBorder();
loadThailandProvinces();
initRainViewerRadar();
renderDropdownMenu();
selectSubcategory('air', 'pm25');
loadLiveEnvironmentData();
loadEonetEvents();
</script>
</body>
</html>
"""

final_html = html[:modal_start] + new_modal + new_script

for target in ['index.html', 'templates/index.html']:
    with open(target, 'w', encoding='utf-8') as f:
        f.write(final_html)
    print(f'Wrote {target}: {len(final_html)} bytes')
