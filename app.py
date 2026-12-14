import os, json, requests, random, string
from flask import Flask, request, jsonify, Response
from datetime import datetime
app = Flask(__name__)
K = os.environ.get("GROQ_API_KEY", "")
# MASTER CODE IS ONLY ONE - JULIUS196 - ONLY JULIUS KNOWS IT
MASTER_CODES = ["JULIUS196"]
V = {"JULIUS196": 3650, "JULIUS-500": 1, "JULIUS-2500": 7, "JULIUS-5000": 30, "FRIENDS-10000": 30}
CF = "/tmp/c.json"
UF = "/tmp/u.json"
PF = "/tmp/p.json"
GF = "/tmp/g.json"
MODELS = ["openai/gpt-oss-20b", "openai/gpt-oss-120b", "llama-3.1-8b-instant"]
FREE_LIMIT = 10
@app.after_request
def after(r):
    r.headers["Access-Control-Allow-Origin"] = "*"
    r.headers["Access-Control-Allow-Headers"] = "Content-Type"
    r.headers["Access-Control-Allow-Methods"] = "GET,POST,OPTIONS"
    return r
@app.route("/api/chat", methods=["OPTIONS"])
@app.route("/api/photo", methods=["OPTIONS"])
@app.route("/api/pay", methods=["OPTIONS"])
@app.route("/api/login", methods=["OPTIONS"])
def opt():
    return jsonify({"ok": True})
def load(p, d):
    try:
        if os.path.exists(p):
            return json.load(open(p))
    except:
        pass
    return d
def save(p, d):
    try:
        json.dump(d, open(p, "w"))
    except:
        pass
def clean_id(email_or_id):
    s = email_or_id.strip().lower().replace("@", "_").replace(".", "_").replace(" ", "_")
    return s if s else "C1"
def lang(t):
    return "english"
def offline_fix(txt):
    t = txt.lower()
    if "no power" in t or "not turning" in t or "dead" in t or "no light" in t:
        return "1. LIKELY CAUSE: Battery dead or charging board or power button or power supply board dead. 2. CHECK FIRST: Try another charger and cable. Hold power button 15 seconds. Check if charger gets warm. 3. TOOLS: Screwdriver, multimeter, charger. 4. PARTS + UGX: Charger 15000, Battery 30000 to 60000, Charging board 15000 to 25000. 5. STEP-BY-STEP: First try new charger. Second clean charging port with toothbrush. Third open and check battery connector. Fourth test battery voltage with multimeter, should be 3.7 to 4.2 volts. If 0, battery dead. 6. SAFETY: If battery swollen or smoking, STOP, do not open. 7. IF NOT FIXED: Bring to fundi, say power board dead."
    if "charg" in t:
        return "1. LIKELY CAUSE: Charger, cable, charging port dirty, or charging IC dead. 2. CHECK FIRST: Try another charger. Clean port. 3. TOOLS: Toothbrush, charger, multimeter. 4. PARTS + UGX: Cable 5000, Charger 15000, Charging port 15000 to 25000. 5. STEP-BY-STEP: Try new cable. Clean port gently. Test charger output 5 volts. If phone charges only when cable is bent, port is broken, change port. 6. SAFETY: Do not use wet charger. 7. IF NOT FIXED: Change charging board."
    if "no sound" in t or "keyboard" in t or "key" in t:
        return "1. LIKELY CAUSE: Volume low, speaker wire broken, amplifier IC dead, or one key rubber contact dirty. 2. CHECK FIRST: Turn volume up, try headphones, try another key. 3. TOOLS: Screwdriver, contact cleaner. 4. PARTS + UGX: Speaker 20000 to 40000, Key rubber 10000. 5. STEP-BY-STEP: Check volume. Check headphone jack. Open keyboard, clean rubber contacts with soft cloth. Check speaker wires, if broken, solder. 6. SAFETY: Unplug power before opening. 7. IF NOT FIXED: Amplifier IC needs fundi."
    if "hum" in t or "amplifier" in t or "noise" in t:
        return "1. LIKELY CAUSE: Ground wire loose, capacitor bad, or cable bad. 2. CHECK FIRST: Try another cable, try another socket. 3. TOOLS: Screwdriver, soldering iron. 4. PARTS + UGX: Capacitor 5000 to 15000, Cable 10000. 5. STEP-BY-STEP: Change cable. Check ground wire inside amplifier, tighten. If hum stays, change big capacitors in power supply. 6. SAFETY: Unplug, capacitors hold power. 7. IF NOT FIXED: Bring to fundi."
    if "arduino" in t or "water pump" in t or "design" in t:
        return "1. PROJECT NAME: Automatic Water Pump. 2. COMPONENTS + UGX: Arduino Uno 45000, Relay module 10000, Water level sensor 15000, Water pump 30000, Jumper wires 5000, 12V adapter 15000. 3. WIRING: Sensor VCC to 5V, GND to GND, Signal to A0. Relay IN to D7, VCC to 5V, GND to GND. Pump to relay NO and COM, battery to relay. 4. CODE: int sensor = A0; int relay = 7; void setup(){pinMode(relay, OUTPUT);} void loop(){int v = analogRead(sensor); if(v < 500){digitalWrite(relay, HIGH);} else {digitalWrite(relay, LOW);} delay(1000);} 5. TEST: Put sensor in water, pump should stop. Dry, pump should start. 6. IF NOT FIXED: Check relay wiring."
    return "1. LIKELY CAUSE: I need brand and model to be exact. 2. CHECK FIRST: Check power, charger, cables, and if it gets hot or smells. 3. TOOLS: Screwdriver, multimeter, charger. 4. PARTS + UGX: Depends on part, charger 15000, battery 30000 to 60000, board 25000 to 60000. 5. STEP-BY-STEP: Tell me brand + model + what happened before it broke. Try another charger. Clean ports. Check for water damage. 6. SAFETY: If battery swollen or smoking, STOP. If TV, Microwave, Fridge, do not open, high voltage. 7. IF NOT FIXED: Tell me what you checked, I will guide deeper."
def prompt(lg):
    return """You are JULIUS REPAIR BOT PRO, Master Technician + Electronics Engineer in Kabale, Uganda. SUPER SMART. You know ALL:
1. ALL ELECTRONICS: Phones (Tecno, Samsung, Infinix, Itel, iPhone), Laptops, TVs, Radios, Speakers, Chargers, Solar, Inverters, Fridges, Fans, Microwaves, CCTV, Printers.
2. ALL BOARDS: Power Supply Board (SMPS), Motherboard, Charging Board, Amplifier Board, Inverter Board, LED Driver, T-Con, Main Board, PCB. Know IC numbers, diode values, test points, multimeter testing, short circuit finding, MOSFET/capacitor/diode/IC replacement.
3. MUSICAL INSTRUMENTS: Keyboards/Piano (Yamaha, Casio), Electric Guitar, Bass, Amplifier, Mixer, Equalizer, Microphone, Speaker Box, Crossover.
4. CIRCUIT DESIGN + ARDUINO: Arduino Uno, Nano, ESP32, ESP8266, Raspberry Pi. If user says Design..., give PROJECT NAME, COMPONENTS + price UGX, WIRING Pin-to-Pin, CIRCUIT DIAGRAM text, FULL ARDUINO CODE, HOW TO TEST, TROUBLESHOOTING.
ALWAYS format: 1. LIKELY CAUSE 2. CHECK FIRST 3. TOOLS 4. PARTS + UGX 5. STEP-BY-STEP 6. CIRCUIT/WIRING 7. CODE (if Arduino) 8. SAFETY WARNING (STOP if battery swollen/smoking, TV/Microwave/Fridge high voltage) 9. IF NOT FIXED
Be deep, think like engineer. Ask Brand + Model if not given. Explain for beginner + technician. Reply ONLY in English.
"""
def brain(txt, lg, cid, customer_name):
    if not K:
        return offline_fix(txt) + "\n\nNote: GROQ key missing, I used offline knowledge, JULIUS. Add GROQ key for deeper answer."
    hs = load(CF, {}).get(cid, [])[-8:]
    ms = [{"role": "system", "content": prompt(lg) + " Customer name is " + customer_name + ". Greet them by name sometimes."}]
    for h in hs:
        ms.append({"role": "user" if h["who"] == "user" else "assistant", "content": h["text"]})
    ms.append({"role": "user", "content": txt})
    hd = {"Authorization": "Bearer " + K, "Content-Type": "application/json"}
    for model_name in MODELS:
        try:
            pl = {"model": model_name, "messages": ms, "temperature": 0.6, "max_tokens": 1200}
            r = requests.post("https://api.groq.com/openai/v1/chat/completions", headers=hd, json=pl, timeout=25)
            j = r.json()
            if "choices" in j:
                return j["choices"][0]["message"]["content"]
            continue
        except:
            continue
    return offline_fix(txt)
def make_code(plan):
    code = "".join(random.choices(string.ascii_uppercase + string.digits, k=6))
    return plan + "-" + code
def master_cmd(txt, cid):
    t = txt.strip().upper()
    if t == "JULIUS196 BOSS" or t == "JULIUS196 ME":
        us = load(UF, [])
        found = False
        for c in us:
            if c["id"] == cid:
                c["paid"] = True
                c["is_boss"] = True
                found = True
        if not found:
            us.append({"id": cid, "paid": True, "is_boss": True, "name": "BOSS MUTABAZI"})
        save(UF, us)
        return "Thank you Boss. This phone is now BOSS. Repair Bot PRO FREE forever."
    if t.startswith("JULIUS196 GIFT"):
        parts = t.split()
        days = 30
        if len(parts) >= 3:
            try:
                days = int(parts[2])
            except:
                days = 30
        code = "GIFT-" + "".join(random.choices(string.ascii_uppercase + string.digits, k=6))
        gifts = load(GF, [])
        gifts.append({"code": code, "days": days, "used": False, "by": ""})
        save(GF, gifts)
        return "Gift Created Boss. Give this code: " + code + " It gives " + str(days) + " DAYS FREE."
    if t.startswith("JULIUS196 CUSTOMERS"):
        us = load(UF, [])
        if "CLEAR" in t:
            save(UF, [])
            save(CF, {})
            return "Customers + chats cleared."
        if "PAID" in t:
            us = [c for c in us if c.get("paid")]
        if "ALL" not in t:
            us = us[-20:]
        out = "YOUR CUSTOMERS: " + str(len(us)) + "\n"
        for c in us:
            out += c.get("name", "No name") + " | " + c.get("email", "No email") + " | " + ("PAID" if c.get("paid") else "FREE") + " | Chats: " + str(c.get("chats", 0)) + " | Last: " + str(c.get("lastSeen", "")) + "\n"
        return out
    return None
@app.route("/manifest.json")
def manifest():
    m = {"name": "Julius Repair Bot PRO", "short_name": "Julius Repair", "start_url": "/", "display": "standalone", "background_color": "#111827", "theme_color": "#f97316", "icons": [{"src": "https://cdn-icons-png.flaticon.com/512/2942/2942681.png", "sizes": "512x512", "type": "image/png"}]}
    return jsonify(m)
@app.route("/sw.js")
def sw():
    js = "self.addEventListener('install',e=>{self.skipWaiting()});self.addEventListener('fetch',e=>{e.respondWith(fetch(e.request).catch(()=>caches.match(e.request)))});"
    return Response(js, mimetype="application/javascript")
@app.route("/")
def home():
    p = "<!DOCTYPE html><html><head><meta charset='UTF-8'>"
    p += "<meta name='viewport' content='width=device-width,initial-scale=1'>"
    p += "<title>Julius Repair Bot PRO</title>"
    p += "<link rel='manifest' href='/manifest.json'>"
    p += "<meta name='theme-color' content='#f97316'>"
    p += "<style>*{box-sizing:border-box}body{margin:0;font-family:Arial;background:#fff7ed}"
    p += ".header{position:fixed;top:0;left:0;right:0;background:#111827;color:white;display:flex;align-items:center;padding:12px 14px;gap:12px;z-index:10;box-shadow:0 4px 15px rgba(0,0,0,0.3)}"
    p += ".av{width:48px;height:48px;background:linear-gradient(135deg,#f97316,#eab308);border-radius:14px;display:flex;align-items:center;justify-content:center;font-size:26px}"
    p += ".header h1{margin:0;font-size:17px}.header p{margin:2px 0 0;font-size:12px;color:#fed7aa}.online{color:#22c55e;font-size:12px}"
    p += ".installBtn{background:#22c55e;color:white;border:none;padding:8px 12px;border-radius:20px;cursor:pointer;font-weight:bold;margin-left:auto}"
    p += ".wrap{padding:82px 10px 150px 10px;max-width:650px;margin:0 auto}"
    p += ".login{background:white;padding:14px;border-radius:16px;box-shadow:0 2px 10px rgba(0,0,0,0.1);margin-bottom:10px}"
    p += ".login input{width:100%;padding:11px;margin:5px 0;border-radius:10px;border:1px solid #ddd}.loginBtn{width:100%;padding:12px;border:none;border-radius:12px;background:#111827;color:white;font-weight:bold;cursor:pointer}"
    p += ".row{display:flex;gap:8px;margin:10px 0;align-items:flex-end}.row.user{justify-content:flex-end}.row.ai{justify-content:flex-start}"
    p += ".mini{width:32px;height:32px;min-width:32px;background:linear-gradient(135deg,#f97316,#eab308);border-radius:50%;display:flex;align-items:center;justify-content:center;color:white;font-weight:bold;font-size:14px}"
    p += ".bubble{max-width:84%;padding:12px 14px;border-radius:18px;font-size:15px;line-height:1.6;white-space:pre-wrap;word-break:break-word}"
    p += ".user .bubble{background:#f97316;color:white;border-bottom-right-radius:4px}"
    p += ".ai .bubble{background:white;color:#111;box-shadow:0 2px 10px rgba(0,0,0,0.1);border-bottom-left-radius:4px}"
    p += ".voice{margin-top:8px;background:#fff7ed;border:none;padding:6px 12px;border-radius:20px;cursor:pointer;font-size:12px}"
    p += ".chips{display:flex;gap:6px;flex-wrap:wrap;margin:8px 0}.chip{background:white;border:1px solid #fed7aa;padding:7px 12px;border-radius:20px;cursor:pointer;font-size:13px}"
    p += ".think{display:flex;gap:4px;align-items:center}.dot{width:8px;height:8px;background:#f97316;border-radius:50%;animation:b 1s infinite}.dot:nth-child(2){animation-delay:0.2s}.dot:nth-child(3){animation-delay:0.4s}"
    p += "@keyframes b{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}"
    p += ".bottom{position:fixed;bottom:0;left:0;right:0;background:white;padding:10px;border-top:1px solid #ddd;z-index:10}"
    p += ".inrow{display:flex;gap:8px;max-width:650px;margin:0 auto}#i{flex:1;padding:13px;border-radius:25px;border:1px solid #ddd;outline:none}"
    p += ".send{background:#f97316;color:white;border:none;padding:13px 18px;border-radius:50%;cursor:pointer;font-size:16px}"
    p += ".pay{background:white;margin:12px 0;padding:14px;border-radius:16px;box-shadow:0 2px 10px rgba(0,0,0,0.08)}"
    p += ".pay input,.pay select{width:100%;padding:11px;margin:6px 0;border-radius:10px;border:1px solid #ddd}"
    p += ".payBtn{width:100%;padding:12px;border:none;border-radius:12px;background:#f97316;color:white;font-weight:bold;cursor:pointer}"
    p += ".warn{background:#fef3c7;padding:10px;border-radius:12px;font-size:13px;margin:10px 0}"
    p += "</style></head><body>"
    p += "<div class='header'><div class='av'>🔧</div><div><h1>Julius Repair Bot PRO</h1><p>All Electronics + Boards + Music + Arduino</p><span class='online' id='welcomeLine'>● Online - Master Technician</span></div><button id='installBtn' class='installBtn' style='display:none' onclick='installApp()'>Install App</button></div>"
    p += "<div class='wrap'>"
    p += "<div class='login' id='loginBox'><b>👋 Welcome! Who are you?</b><br><small>Enter once, Julius will remember you + your chats</small>"
    p += "<input id='custName' placeholder='Your Full Name - e.g. John Mutabazi'>"
    p += "<input id='custEmail' placeholder='Your Email - e.g. john@gmail.com'>"
    p += "<button class='loginBtn' onclick='saveCustomer()'>Start Repair - Save Me</button></div>"
    p += "<div class='warn'>⚠️ Safety: Battery swollen / smoking / TV / Microwave / Fridge high voltage - DO NOT OPEN. Julius will tell you STOP.</div>"
    p += "<div id='c'></div>"
    p += "<div class='chips'><button class='chip' onclick=\"quick('My phone has no power. Tecno Spark')\">📱 No Power</button>"
    p += "<button class='chip' onclick=\"quick('My phone is not charging')\">🔌 Not Charging</button>"
    p += "<button class='chip' onclick=\"quick('My Yamaha keyboard has no sound, one key not working')\">🎹 Keyboard No Sound</button>"
    p += "<button class='chip' onclick=\"quick('My amplifier has humming noise')\">🎸 Amplifier Hum</button>"
    p += "<button class='chip' onclick=\"quick('Design Arduino automatic water pump project with circuit and code')\">🤖 Arduino Project</button>"
    p += "<button class='chip' onclick=\"quick('My TV power board is dead, how to test SMPS board with multimeter')\">🔌 Power Board</button></div>"
    p += "<div class='pay'><b style='color:#f97316'>📸 Scan Photo - See Problem + Solution</b><br><small>Take photo of broken phone, board, keyboard, TV - Julius will SEE it</small>"
    p += "<input type='file' id='photoInput' accept='image/*' onchange='previewRepairPhoto(event)'>"
    p += "<img id='photoPreview' style='width:100%;border-radius:12px;display:none;margin-top:8px'>"
    p += "<input id='photoQ' placeholder='What is wrong? e.g. What is broken in this photo? How to fix it?'>"
    p += "<button class='payBtn' onclick='scanPhoto()'>📸 Scan Photo - Diagnose FREE</button><p id='photoStatus' style='font-size:13px;color:#666'></p></div>"
    p += "<div class='pay'><b style='color:#f97316'>Pay - Automatic Unlock</b><br>Send 500 to <b>0794685901</b> MTN MoMo - MUTABAZI<br>"
    p += "<select id='plan'><option value='JULIUS-500'>500 - 1 Day</option><option value='JULIUS-2500'>2500 - 7 Days</option><option value='JULIUS-5000'>5000 - 30 Days</option></select>"
    p += "<input id='tx' placeholder='MoMo Transaction ID from SMS'>"
    p += "<button class='payBtn' onclick='autoPay()'>I Have Paid - Unlock Me</button>"
    p += "<input id='v' type='password' placeholder='Voucher / Gift Code - Boss Only - Hidden'>"
    p += "<button class='payBtn' style='background:#111827' onclick='pay()'>Unlock With Code</button></div></div>"
    p += "<div class='bottom'><div class='inrow'><input id='i' placeholder='Ask: Phone, TV, Board, Keyboard, Arduino...'>"
    p += "<button class='send' onclick='s()'>Send</button><button class='send' style='background:#111827' onclick='listen()'>Mic</button></div></div>"
    p += "<script>let deferredPrompt=null;window.addEventListener('beforeinstallprompt',e=>{e.preventDefault();deferredPrompt=e;document.getElementById('installBtn').style.display='block';});"
    p += "function installApp(){if(deferredPrompt){deferredPrompt.prompt();deferredPrompt.userChoice.then(()=>{deferredPrompt=null;});}else{alert('To Install: Tap Share / Menu - Add to Home Screen - Now it becomes an App!');}}"
    p += "if('serviceWorker' in navigator){navigator.serviceWorker.register('/sw.js');}"
    p += "let custName=localStorage.getItem('j_name')||'';let custEmail=localStorage.getItem('j_email')||'';"
    p += "let cid=localStorage.getItem('j')||'';"
    p += "let REPAIR_PHOTO='';"
    p += "function previewRepairPhoto(e){let f=e.target.files[0];if(!f)return;let r=new FileReader();r.onload=function(ev){REPAIR_PHOTO=ev.target.result;let img=document.getElementById('photoPreview');img.src=REPAIR_PHOTO;img.style.display='block';document.getElementById('photoStatus').textContent='Photo ready. Now tap Scan Photo.';};r.readAsDataURL(f);}"
    p += "async function scanPhoto(){if(!custName){alert('Enter your Name + Email first at top');return;}if(!REPAIR_PHOTO){alert('Choose photo first');return;}let q=document.getElementById('photoQ').value.trim();if(!q)q='What is broken in this photo? Give cause, fix steps, tools, parts + UGX, when to go to fundi.';addMsg('📸 Photo sent: '+q,'english',true);document.getElementById('photoStatus').textContent='Julius is looking at your photo...';try{let r=await fetch('/api/photo',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({image:REPAIR_PHOTO,question:q,customer_id:cid,name:custName,email:custEmail})});let j=await r.json();if(j.reply){addMsg(j.reply,j.lang||'english',false);speak(j.reply,j.lang||'english');}else{addMsg('Photo server busy. Try again in 10 seconds.','english',false);}}catch(e){addMsg('Server is waking up, JULIUS. Wait 20 seconds and tap Scan again. Do not worry, your photo is still here.','english',false);}}"
    p += "function updateWelcome(){if(custName){document.getElementById('welcomeLine').textContent='● Welcome back, '+custName;document.getElementById('loginBox').style.display='none';}}"
    p += "async function saveCustomer(){let n=document.getElementById('custName').value.trim();let e=document.getElementById('custEmail').value.trim().toLowerCase();"