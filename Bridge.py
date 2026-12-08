from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
import yfinance as yf

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

HTML_APP = """<!DOCTYPE html>
<html lang="gu">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<meta name="theme-color" content="#0b1120">
<meta name="apple-mobile-web-app-capable" content="yes">
<title>RAJ THEORY LIVE</title>
<style>
 :root {
 --bg: #0b1120; --card: #131c31; --border: #23304d;
 --text: #f1f5f9; --muted: #94a3b8; --green: #10b981;
 --red: #ef4444; --gold: #f59e0b; --blue: #3b82f6;
 }
 * { box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }
 body { background: var(--bg); color: var(--text); padding-bottom: 75px; }
 header { background: #0f172a; padding: 12px 16px; border-bottom: 1px solid var(--border); display: flex; justify-content: space-between; align-items: center; position: sticky; top: 0; z-index: 50; }
 .brand { font-weight: 800; font-size: 16px; letter-spacing: 0.5px; color: var(--gold); }
 .live-pill { font-size: 11px; padding: 3px 8px; border-radius: 12px; background: rgba(16,185,129,0.15); color: var(--green); border: 1px solid rgba(16,185,129,0.4); font-weight: 700; }
 .container { padding: 12px; max-width: 520px; margin: auto; }
 .script-bar { display: flex; gap: 8px; margin-bottom: 10px; }
 select, input { background: var(--card); color: var(--text); border: 1px solid var(--border); padding: 10px; border-radius: 8px; font-size: 14px; outline: none; }
 select { flex: 1; font-weight: 700; }
 .btn { background: var(--blue); color: #fff; border: none; padding: 10px 14px; border-radius: 8px; font-weight: 700; font-size: 13px; cursor: pointer; }
 .btn-green { background: var(--green); color: #052e16; }
 .btn-gold { background: var(--gold); color: #1c1917; }
 .ohlc-strip { background: var(--card); border: 1px solid var(--border); border-radius: 10px; padding: 10px 12px; margin-bottom: 10px; }
 .ohlc-top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; }
 .ltp-box { font-size: 20px; font-weight: 800; color: #fff; }
 .badge { font-size: 11px; font-weight: 800; padding: 3px 8px; border-radius: 6px; }
 .bg-green { background: rgba(16,185,129,0.2); color: var(--green); }
 .bg-red { background: rgba(239,68,68,0.2); color: var(--red); }
 .input-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 6px; }
 .input-grid label { font-size: 10px; color: var(--muted); display: block; margin-bottom: 2px; }
 .input-grid input { width: 100%; padding: 7px 6px; font-size: 13px; font-weight: 700; text-align: center; }
 .open-bar { display: flex; gap: 8px; margin-top: 8px; align-items: center; }
 .open-bar input { flex: 1; border-color: var(--gold); font-weight: 800; color: var(--gold); }
 .card-box { background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 12px; margin-bottom: 12px; }
 .card-header { font-size: 13px; font-weight: 800; color: var(--gold); padding-bottom: 8px; border-bottom: 1px solid var(--border); margin-bottom: 8px; display: flex; justify-content: space-between; }
 .line-row { padding: 8px 6px; border-bottom: 1px dashed #1e293b; font-size: 13px; line-height: 1.45; }
 .line-row:last-child { border-bottom: none; }
 .line-row.highlight { background: rgba(16,185,129,0.1); border-left: 3px solid var(--green); border-radius: 4px; padding-left: 8px; }
 .line-row.highlight-sell { background: rgba(239,68,68,0.1); border-left: 3px solid var(--red); border-radius: 4px; padding-left: 8px; }
 .num { font-weight: 800; color: #38bdf8; }
 .t-green { color: var(--green); font-weight: 800; }
 .t-red { color: var(--red); font-weight: 800; }
 table { width: 100%; border-collapse: collapse; font-size: 12.5px; }
 th, td { padding: 8px 6px; text-align: right; border-bottom: 1px solid #1e293b; }
 th:first-child, td:first-child { text-align: left; color: var(--muted); }
 .nav { position: fixed; bottom: 0; left: 0; right: 0; background: #0f172a; border-top: 1px solid var(--border); display: flex; justify-content: space-around; padding: 8px 0; z-index: 50; }
 .nav button { background: none; border: none; color: var(--muted); font-size: 12px; font-weight: 700; padding: 6px 12px; cursor: pointer; }
 .nav button.active { color: var(--gold); border-bottom: 2px solid var(--gold); }
 .tab { display: none; }
 .tab.active { display: block; }
 .note { font-size: 11px; color: var(--muted); margin-top: 6px; line-height: 1.4; }
</style>
</head>
<body>
<header>
 <div class="brand">⚡ RAJ THEORY LIVE</div>
 <div id="connStatus" class="live-pill">READY</div>
</header>
<div class="container">
 <div class="script-bar">
 <select id="scriptSelect" onchange="loadScript()"></select>
 <button class="btn" onclick="addNewScript()">+ Script</button>
 <button class="btn btn-green" onclick="fetchLiveAuto(true)">↻ Live</button>
 </div>
 <div class="ohlc-strip">
 <div class="ohlc-top">
 <div>
 <div style="font-size:11px;color:var(--muted);">LIVE / LAST PRICE</div>
 <div class="ltp-box" id="ltpDisplay">25935.35</div>
 </div>
 <div style="text-align:right;">
 <span id="msfBadge" class="badge bg-green">MSF: GREEN (25845.6)</span>
 <div id="dirBadge" style="font-size:11px;color:var(--muted);margin-top:4px;">Director: 2+2 | Buf: 19.6</div>
 </div>
 </div>
 <div class="input-grid">
 <div><label>Prev O</label><input type="number" step="0.05" id="prevO"></div>
 <div><label>Prev H</label><input type="number" step="0.05" id="prevH"></div>
 <div><label>Prev L</label><input type="number" step="0.05" id="prevL"></div>
 <div><label>Prev C</label><input type="number" step="0.05" id="prevC"></div>
 </div>
 <div class="open-bar">
 <input type="number" step="0.05" id="todayO" placeholder="9:08 Today Open (O)">
 <button class="btn btn-gold" onclick="calculateAll(true)">કાર્ડ બનાવો</button>
 </div>
 </div>
 <div id="tab1" class="tab active">
 <div class="card-box">
 <div class="card-header">
 <span id="cardHeaderTitle">6-LINE ANCHOR CARD</span>
 <span id="cardRangeTag">R: 268.2</span>
 </div>
 <div id="sixLineOutput"></div>
 </div>
 <div class="note">* જ્યાં રાજ થીયરી (MSF + RC/FC 11.8%) અને 6-લાઈન કાર્ડ એકસાથે મળે છે તે લાઈન હાઈલાઈટ થઈને દેખાશે.</div>
 </div>
 <div id="tab2" class="tab">
 <div class="card-box">
 <div class="card-header"><span>RAJ THEORY (RC / FC ± 7.3% BUFFER)</span></div>
 <table>
 <thead><tr><th>Level</th><th>RC (તેજી)</th><th>FC (મંદી)</th></tr></thead>
 <tbody id="rajTableBody"></tbody>
 </table>
 </div>
 <div class="card-box">
 <div class="card-header"><span>GANN SQUARE OF 9 & CAMARILLA</span></div>
 <table>
 <thead><tr><th>Indicator</th><th>Bullish</th><th>Bearish</th></tr></thead>
 <tbody id="gannTableBody"></tbody>
 </table>
 </div>
 </div>
 <div id="tab3" class="tab">
 <div class="card-box">
 <div class="card-header"><span>3:30 PM EOD CLOSE SAVE</span></div>
 <div class="input-grid">
 <div><label>Today O</label><input type="number" step="0.05" id="eodO"></div>
 <div><label>Today H</label><input type="number" step="0.05" id="eodH"></div>
 <div><label>Today L</label><input type="number" step="0.05" id="eodL"></div>
 <div><label>Today C</label><input type="number" step="0.05" id="eodC"></div>
 </div>
 <button class="btn btn-gold" style="width:100%;margin-top:8px;" onclick="saveEOD()">આજનો OHLC માસ્ટર ડેટામાં સેવ કરો</button>
 </div>
 </div>
</div>
<div class="nav">
 <button class="active" onclick="switchTab('tab1', this)">📋 6-LINE CARD</button>
 <button onclick="switchTab('tab2', this)">📐 RAJ & GANN</button>
 <button onclick="switchTab('tab3', this)">⚙️ EOD SAVE</button>
</div>
<script>
const DEFAULT_SCRIPTS = {
 "NIFTY 50": { symbol: "^NSEI", o: 25885.15, h: 26142.05, l: 25873.85, c: 25935.35, msf: 25845.60, prevMsf: 25801.39, prevBd: 25838.18, todayO: 25950.00 },
 "BANKNIFTY": { symbol: "^NSEBANK", o: 53400.00, h: 53820.00, l: 53290.00, c: 53650.00, msf: 53420.00, prevMsf: 53310.00, prevBd: 53450.00, todayO: 53700.00 },
 "SENSEX": { symbol: "^BSESN", o: 85100.00, h: 85750.00, l: 84980.00, c: 85420.00, msf: 85150.00, prevMsf: 84990.00, prevBd: 85200.00, todayO: 85500.00 },
 "CRUDE OIL": { symbol: "CL=F", o: 5820.00, h: 5910.00, l: 5795.00, c: 5885.00, msf: 5840.00, prevMsf: 5810.00, prevBd: 5830.00, todayO: 5890.00 }
};
let db = JSON.parse(localStorage.getItem('raj_theory_db')) || DEFAULT_SCRIPTS;

function init() {
 const sel = document.getElementById('scriptSelect');
 sel.innerHTML = "";
 Object.keys(db).forEach(k => {
 let opt = document.createElement('option');
 opt.value = k; opt.textContent = k;
 sel.appendChild(opt);
 });
 loadScript();
 fetchLiveAuto(false);
 setInterval(() => fetchLiveAuto(false), 15000);
}

function loadScript() {
 const key = document.getElementById('scriptSelect').value;
 const s = db[key];
 document.getElementById('prevO').value = s.o;
 document.getElementById('prevH').value = s.h;
 document.getElementById('prevL').value = s.l;
 document.getElementById('prevC').value = s.c;
 document.getElementById('todayO').value = s.todayO || s.c;
 document.getElementById('ltpDisplay').textContent = (s.todayO || s.c).toFixed(2);
 calculateAll(false);
}

function addNewScript() {
 const name = prompt("સ્ક્રિપ્ટનું નામ લખો:");
 if (!name) return;
 const key = name.trim().toUpperCase();
 const sym = prompt("Yahoo Symbol (દા.ત. RELIANCE.NS):", key + ".NS") || key;
 db[key] = { symbol: sym, o: 1000, h: 1020, l: 990, c: 1010, msf: 1005, prevMsf: 1000, prevBd: 1001, todayO: 1012 };
 localStorage.setItem('raj_theory_db', JSON.stringify(db));
 init();
 document.getElementById('scriptSelect').value = key;
 loadScript();
 fetchLiveAuto(false);
}

function calculateAll(saveInput) {
 const key = document.getElementById('scriptSelect').value;
 const pO = parseFloat(document.getElementById('prevO').value);
 const pH = parseFloat(document.getElementById('prevH').value);
 const pL = parseFloat(document.getElementById('prevL').value);
 const pC = parseFloat(document.getElementById('prevC').value);
 const tO = parseFloat(document.getElementById('todayO').value) || pC;
 const s = db[key];
 if (saveInput) {
 s.o = pO; s.h = pH; s.l = pL; s.c = pC; s.todayO = tO;
 localStorage.setItem('raj_theory_db', JSON.stringify(db));
 }
 const prevR = Math.max(pH - pL, 0.05);
 const buf = prevR * 0.073;
 const clv = (pC - pL) / prevR;
 const gap = tO - pC;
 const effR = (0.65 * prevR) + (0.35 * tO * 0.01);
 const gannU = Math.pow(Math.sqrt(tO) + 0.125, 2) - tO;
 const gannD = tO - Math.pow(Math.sqrt(tO) - 0.125, 2);
 const isGreen = s.msf >= (s.prevMsf || s.msf);
 const gd = pH - 0.382 * prevR;
 const bd = pL + 0.382 * prevR;
 const pattern = gd < (s.prevBd || bd) ? "3+1" : "2+2";

 const msfBadge = document.getElementById('msfBadge');
 msfBadge.textContent = `MSF: ${isGreen ? 'GREEN' : 'RED'} (${s.msf.toFixed(1)})`;
 msfBadge.className = `badge ${isGreen ? 'bg-green' : 'bg-red'}`;
 document.getElementById('dirBadge').textContent = `Dir: ${pattern} | GD:${gd.toFixed(0)} BD:${bd.toFixed(0)}`;

 const rc118 = pC + prevR * 0.118 + buf;
 const fc118 = pC - prevR * 0.118 - buf;
 const rc236 = pC + prevR * 0.236 + buf;
 const fc236 = pC - prevR * 0.236 - buf;
 const rc382 = pC + prevR * 0.382 + buf;
 const fc382 = pC - prevR * 0.382 - buf;
 const rc618 = pC + prevR * 0.618 + buf;
 const fc618 = pC - prevR * 0.618 - buf;
 const rc100 = pC + prevR * 1.000 + buf;
 const fc100 = pC - prevR * 1.000 - buf;

 document.getElementById('rajTableBody').innerHTML = `
 <tr><td><b>11.8% (Scalp/Trig)</b></td><td class="t-green">${rc118.toFixed(2)}</td><td class="t-red">${fc118.toFixed(2)}</td></tr>
 <tr><td>23.6% (Step 1)</td><td>${rc236.toFixed(2)}</td><td>${fc236.toFixed(2)}</td></tr>
 <tr><td><b>38.2% (Target 1)</b></td><td class="t-green">${rc382.toFixed(2)}</td><td class="t-red">${fc382.toFixed(2)}</td></tr>
 <tr><td><b>61.8% (Target 2)</b></td><td class="t-green">${rc618.toFixed(2)}</td><td class="t-red">${fc618.toFixed(2)}</td></tr>
 <tr><td>100% (Extreme)</td><td>${rc100.toFixed(2)}</td><td>${fc100.toFixed(2)}</td></tr>`;

 const gU45 = Math.pow(Math.sqrt(pC) + 0.25, 2);
 const gD45 = Math.pow(Math.sqrt(pC) - 0.25, 2);
 const gU90 = Math.pow(Math.sqrt(pC) + 0.50, 2);
 const gD90 = Math.pow(Math.sqrt(pC) - 0.50, 2);
 const camH3 = pC + prevR * 1.1 / 4;
 const camL3 = pC - prevR * 1.1 / 4;

 document.getElementById('gannTableBody').innerHTML = `
 <tr><td>Gann 45°</td><td class="t-green">${gU45.toFixed(2)}</td><td class="t-red">${gD45.toFixed(2)}</td></tr>
 <tr><td>Gann 90°</td><td>${gU90.toFixed(2)}</td><td>${gD90.toFixed(2)}</td></tr>
 <tr><td>Camarilla H3/L3</td><td class="t-green">${camH3.toFixed(2)}</td><td class="t-red">${camL3.toFixed(2)}</td></tr>`;

 const step = Math.max(Math.round(tO * 0.001), 5);
 let estL = tO - gannD;
 let estH = tO + effR * 0.69;
 let estC = tO + effR * 0.45;
 if (gap < -80) {
 estL = tO - prevR * 0.308; estH = pC - buf; estC = tO - prevR * 0.12;
 } else if (gap > 80 && clv < 0.35) {
 estH = tO + gannU; estL = pC + buf; estC = pC + prevR * 0.15;
 }
 const buyTrig = Math.max(tO + step, rc118);
 const sellTrig = Math.min(tO - step, fc118);
 const buySL = buyTrig - step * 1.6;
 const sellSL = sellTrig + step * 1.6;

 document.getElementById('cardHeaderTitle').textContent = `${key} | O:${tO.toFixed(0)} L:${estL.toFixed(0)} H:${estH.toFixed(0)} C:${estC.toFixed(0)}`;
 document.getElementById('cardRangeTag').textContent = `R: ${prevR.toFixed(0)}`;

 document.getElementById('sixLineOutput').innerHTML = `
 <div class="line-row"><b>૧. 9:15-9:55 WAIT:</b> સવારનો ઝટકો અને <span class="num">${rc118.toFixed(0)}</span> / <span class="num">${fc118.toFixed(0)}</span> જોવા દેવું</div>
 <div class="line-row"><b>૨. 9:55-10:15 DIP BUY:</b> <span class="num">${estL.toFixed(0)}</span> થી <span class="num">${(estL + step*0.4).toFixed(0)}</span> સપોર્ટ | T: <span class="num">${tO.toFixed(0)}</span> / <span class="num">${rc382.toFixed(0)}</span> | SL: <span class="num">${(estL - step*1.2).toFixed(0)}</span></div>
 <div class="line-row ${isGreen ? 'highlight' : ''}"><b>૩. 10:15-11:30 BUY (RC):</b> <span class="t-green">${buyTrig.toFixed(0)}+</span> ટકે | T: <span class="num">${rc382.toFixed(0)}</span> / <span class="num">${rc618.toFixed(0)}</span> | SL: <span class="num">${buySL.toFixed(0)}</span></div>
 <div class="line-row"><b>૪. 11:30-11:45 REV SELL:</b> <span class="num">${(estH - step*0.4).toFixed(0)}</span> થી <span class="num">${(estH + step*0.4).toFixed(0)}</span> અટકે | T: <span class="num">${tO.toFixed(0)}</span> | SL: <span class="num">${(estH + step*1.2).toFixed(0)}</span></div>
 <div class="line-row ${!isGreen ? 'highlight-sell' : ''}"><b>૫. 1:15-1:30 SELL (FC):</b> <span class="t-red">${sellTrig.toFixed(0)}</span> તૂટે | T: <span class="num">${fc382.toFixed(0)}</span> / <span class="num">${fc618.toFixed(0)}</span> | SL: <span class="num">${sellSL.toFixed(0)}</span></div>
 <div class="line-row"><b>૬. 2:25-2:40 EXIT:</b> <span class="num">${(estC - step*0.6).toFixed(0)}</span> થી <span class="num">${(estC + step*0.6).toFixed(0)}</span> નફો બુક કરવો</div>`;
}

function saveEOD() {
 const key = document.getElementById('scriptSelect').value;
 const o = parseFloat(document.getElementById('eodO').value);
 const h = parseFloat(document.getElementById('eodH').value);
 const l = parseFloat(document.getElementById('eodL').value);
 const c = parseFloat(document.getElementById('eodC').value);
 if (!o || !h || !l || !c) return alert("ચારેય આંકડા નાખો.");
 const s = db[key];
 s.prevMsf = s.msf;
 s.msf = s.msf * 0.67 + c * 0.33;
 s.prevBd = s.l + 0.382 * (s.h - s.l);
 s.o = o; s.h = h; s.l = l; s.c = c;
 localStorage.setItem('raj_theory_db', JSON.stringify(db));
 loadScript();
 alert(key + " સેવ થઈ ગયો!");
}

async function fetchLiveAuto(manual = false) {
 const key = document.getElementById('scriptSelect').value;
 const s = db[key];
 document.getElementById('connStatus').textContent = "FETCHING...";
 try {
 const res = await fetch(`/quote?symbol=${encodeURIComponent(s.symbol)}`);
 const data = await res.json();
 if (data.prev_c) {
 s.o = data.prev_o; s.h = data.prev_h; s.l = data.prev_l; s.c = data.prev_c;
 s.todayO = data.today_o || data.ltp;
 localStorage.setItem('raj_theory_db', JSON.stringify(db));
 loadScript();
 document.getElementById('ltpDisplay').textContent = Number(data.ltp).toFixed(2);
 document.getElementById('connStatus').textContent = "LIVE OK";
 }
 } catch (e) {
 document.getElementById('connStatus').textContent = "WAKING...";
 }
}

function switchTab(id, btn) {
 document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
 document.querySelectorAll('.nav button').forEach(b => b.classList.remove('active'));
 document.getElementById(id).classList.add('active');
 btn.classList.add('active');
}
init();
</script>
</body>
</html>"""

@app.get("/", response_class=HTMLResponse)
def home():
    return HTML_APP

@app.get("/quote")
def get_quote(symbol: str = "^NSEI"):
    ticker = yf.Ticker(symbol)
    hist = ticker.history(period="5d")
    if len(hist) < 2:
        return {"error": "No data"}
    prev = hist.iloc[-2]
    curr = hist.iloc[-1]
    return {
        "prev_o": round(float(prev["Open"]), 2),
        "prev_h": round(float(prev["High"]), 2),
        "prev_l": round(float(prev["Low"]), 2),
        "prev_c": round(float(prev["Close"]), 2),
        "today_o": round(float(curr["Open"]), 2),
        "ltp": round(float(curr["Close"]), 2),
    }
 
