import os, json, requests, random, string
from flask import Flask, request, jsonify, Response
from datetime import datetime
app = Flask(__name__)
K = os.environ.get("GROQ_API_KEY", "")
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
def load(p, d):
    try:
        if os.path.exists(p):
            return json.load(open(p))
    except: return d
    return d
def save(p, d):
    try: json.dump(d, open(p, "w"))
    except: pass
def clean_id(e):
    s = e.strip().lower().replace("@", "_").replace(".", "_").replace(" ", "_")
    return s if s else "C1"
def offline_fix(txt):
    t = txt.lower()
    if "no power" in t or "dead" in t or "no light" in t or "black screen" in t:
        return "1. LIKELY CAUSE: Battery dead, charging board dead, power button broken, SMPS dead, fuse blown. 2. CHECK FIRST: Try another charger, hold power 15 seconds, check charging port. 3. TOOLS: Screwdriver, multimeter, charger. 4. PARTS + UGX: Charger 15000, Battery 30000 to 60000, Charging board 15000 to 25000, SMPS 40000 to 80000, Fuse 2000. 5. STEP-BY-STEP: Try new charger 10 mins, clean port, hold Power + Volume Down 15 sec, open and reconnect battery, test battery 3.7 to 4.2V, test port 5V, test SMPS 5V standby, 12V, 24V. 6. CIRCUIT: Battery + to B+, VBUS to charging IC to battery. TV: Fuse to Bridge to Capacitor to MOSFET to Transformer to 12V and 5V. 7. SAFETY: STOP if battery swollen or smoking. Do NOT open TV, Microwave, Fridge, high voltage kills. 8. IF NOT FIXED: Bring to fundi, say power tested, battery tested, fuse tested. 9. TEST POINTS: Battery 3.7V, Port 5V, SMPS 5V, 12V."
    if "charg" in t:
        return "1. LIKELY CAUSE: Charger fake, cable broken, port dirty, charging IC dead, battery dead. 2. CHECK FIRST: Try another charger, clean port, check if charges when bent. 3. TOOLS: Toothbrush, multimeter. 4. PARTS + UGX: Cable 5000, Charger 15000, Port 15000 to 25000, Charging board 15000 to 30000, IC 20000 to 40000, Battery 30000 to 60000. 5. STEP-BY-STEP: Try new cable, clean port, test charger 5V, test port 5V, test IC output 4.2V, test battery 3.7V. 6. CIRCUIT: Charger 5V to VBUS to IC to battery. 7. SAFETY: Do NOT charge swollen battery. STOP if very hot. 8. IF NOT FIXED: Change charging board, then IC needs fundi. 9. TEST POINTS: Charger 5V, Port 5V, IC 4.2V, Battery 3.7V."
    if "no sound" in t or "keyboard" in t or "key" in t or "piano" in t:
        return "1. LIKELY CAUSE: Volume low, speaker wire broken, amplifier IC dead, key rubber dirty, adapter dead. For Yamaha, rubber or contact board dirty. 2. CHECK FIRST: Volume up, try headphones, try another key, check adapter light. 3. TOOLS: Screwdriver, contact cleaner, multimeter. 4. PARTS + UGX: Speaker 20000 to 40000, Rubber 10000, Adapter 20000 to 35000, IC TDA2030 15000 to 30000, Jack 8000. 5. STEP-BY-STEP: Check volume, headphones test, open keyboard, clean rubber with dry cloth, check speaker wires, test adapter 12V or 9V, change one rubber if one key fails. 6. CIRCUIT: Main Board to Amplifier to Speaker, Adapter to power board to main board. 7. SAFETY: Unplug before opening. 8. IF NOT FIXED: IC or main board needs fundi. 9. TEST POINTS: Adapter 12V, Speaker 4 ohm or 8 ohm, Key continuity beep."
    if "hum" in t or "amplifier" in t or "noise" in t or "buzz" in t:
        return "1. LIKELY CAUSE: Ground loose, capacitors dry, cable bad, transformer loose. 2. CHECK FIRST: Try another cable, another socket, disconnect input. 3. TOOLS: Screwdriver, soldering iron, multimeter. 4. PARTS + UGX: Capacitor 4700uF 8000, Capacitor 10000uF 15000, Cable 10000, Transformer 30000 to 60000. 5. STEP-BY-STEP: Change cable, tighten ground, look for swollen capacitors, clean volume pot, test with no input. 6. CIRCUIT: Mains to Transformer to Bridge to Capacitors to Amplifier +V, GND, -V. 7. SAFETY: Unplug, capacitors hold power, wait 10 mins. 8. IF NOT FIXED: Transformer or IC needs fundi. 9. TEST POINTS: +V 35V, -V -35V, Output DC 0V to 0.1V."
    if "arduino" in t or "water pump" in t or "design" in t or "automatic" in t or "esp32" in t:
        return "1. PROJECT: Automatic Water Pump. 2. COMPONENTS + UGX: Arduino Uno 45000, Relay 10000, Sensor 15000, Pump 30000, Wires 5000, Adapter 15000, Breadboard 10000. 3. WIRING: Sensor VCC to 5V, GND to GND, Signal to A0. Relay VCC to 5V, GND to GND, IN to D7. Pump + to Relay NO, Pump - to Adapter -. Relay COM to Adapter +. Buzzer + to D8, - to GND. 4. CIRCUIT: Sensor to A0 to Arduino to D7 to Relay to Pump. 5. CODE: int sensor=A0; int relay=7; void setup(){pinMode(relay,OUTPUT);} void loop(){int v=analogRead(sensor); if(v<500){digitalWrite(relay,HIGH);} else{digitalWrite(relay,LOW);} delay(1000);} 6. TEST: Dry pump starts, in water pump stops. 7. SAFETY: Do NOT put Arduino in water. Never power pump from Arduino 5V. 8. IF NOT FIXED: Change threshold 500 to 600, check adapter."
    if "tv" in t:
        return "1. LIKELY CAUSE: SMPS dead, fuse blown, capacitors swollen, backlight dead, T-Con dead. 2. CHECK FIRST: Standby light, sound, torch test. 3. TOOLS: Screwdriver, multimeter. 4. PARTS + UGX: Fuse 2000, Capacitors 5000 to 15000, SMPS 50000 to 90000, Backlight 30000 to 60000, T-Con 30000 to 60000. 5. STEP-BY-STEP: Unplug 5 mins, check fuse, check swollen caps, test SMPS 5V, 12V, 24V, torch test for backlight. 6. CIRCUIT: Mains to Fuse to SMPS to Main to T-Con to Panel. 7. SAFETY: STOP, TV high voltage, capacitors hold 300V. 8. IF NOT FIXED: Bring to fundi. 9. TEST POINTS: SMPS 5V, 12V, 24V, Backlight 100V to 200V."
    if "fridge" in t:
        return "1. LIKELY CAUSE: Thermostat dead, relay dead, gas low, seal leaking, fan dead. 2. CHECK FIRST: Light, compressor hum, fan. 3. TOOLS: Screwdriver, multimeter. 4. PARTS + UGX: Thermostat 25000 to 40000, Relay 15000, Fan 30000, Seal 25000, Gas 80000 to 120000. 5. STEP-BY-STEP: Clean coils, turn thermostat to max, if clicks every 2 mins relay dead, check seal with paper, check fan. 6. CIRCUIT: Power to Thermostat to Relay to Compressor. 7. SAFETY: STOP, high voltage and gas, do NOT cut pipes. 8. IF NOT FIXED: Call fundi. 9. TEST POINTS: Compressor 5 to 20 ohm."
    return "1. LIKELY CAUSE: Need brand and model. 2. CHECK FIRST: Power, charger, cables, hot or smell. Tell brand + model + what happened. 3. TOOLS: Screwdriver, multimeter. 4. PARTS + UGX: Charger 15000, Battery 30000 to 60000, Board 25000 to 60000. 5. STEP-BY-STEP: Tell brand + model, try another charger, clean ports, check water, burn, swollen battery, test battery 3.7V, charger 5V. 6. CIRCUIT: Power to power board to main board to display or speaker. 7. SAFETY: If battery swollen or smoking, STOP. If TV, Microwave, Fridge, do NOT open, high voltage. 8. IF NOT FIXED: Tell what you checked, send photo."
def prompt():
    return "You are JULIUS REPAIR BOT PRO, Master Technician + Electronics Engineer in Kabale, Uganda. You know ALL: Phones, Laptops, TVs, Radios, Speakers, Chargers, Solar, Inverters, Fridges, Fans, Microwaves, CCTV, Printers. Boards: SMPS, Motherboard, Charging Board, Amplifier Board, Inverter Board, LED Driver, T-Con, Main Board, PCB. Know IC numbers, test points, multimeter testing, short finding, MOSFET, capacitor, diode, IC replacement. Music: Keyboards, Piano Yamaha Casio, Guitar, Bass, Amplifier, Mixer, Equalizer, Microphone, Speaker Box, Crossover. Arduino: Uno, Nano, ESP32, ESP8266, Raspberry Pi. If user says Design, give PROJECT NAME, COMPONENTS + price UGX, WIRING Pin-to-Pin, CIRCUIT DIAGRAM text, FULL ARDUINO CODE, HOW TO TEST, TROUBLESHOOTING. ALWAYS format: 1. LIKELY CAUSE 2. CHECK FIRST 3. TOOLS 4. PARTS + UGX 5. STEP-BY-STEP 6. CIRCUIT/WIRING 7. CODE if Arduino 8. SAFETY WARNING 9. IF NOT FIXED. Be deep. Ask Brand + Model if not given. Reply ONLY in English."
def brain(txt, cid, name):
    if not K:
        return offline_fix(txt)
    hs = load(CF, {}).get(cid, [])[-8:]
    ms = [{"role": "system", "content": prompt() + " Customer name is " + name}]
    for h in hs:
        ms.append({"role": "user" if h["who"] == "user" else "assistant", "content": h["text"]})
    ms.append({"role": "user", "content": txt})
    hd = {"Authorization": "Bearer " + K, "Content-Type": "application/json"}
    for m in MODELS:
        try:
            pl = {"model": m, "messages": ms, "temperature": 0.6, "max_tokens": 1200}
            r = requests.post("https://api.groq.com/openai/v1/chat/completions", headers=hd, json=pl, timeout=25)
            j = r.json()
            if "choices" in j:
                return j["choices"][0]["message"]["content"]
        except: continue
    return offline_fix(txt)
def make_code(plan):
    return plan + "-" + "".join(random.choices(string.ascii_uppercase + string.digits, k=6))
def master_cmd(txt, cid):
    t = txt.strip().upper()
    if t == "JULIUS196 BOSS" or t == "JULIUS196 ME":
        us = load(UF, [])
        f = False
        for c in us:
            if c["id"] == cid:
                c["paid"] = True
                c["is_boss"] = True
                f = True
        if not f:
            us.append({"id": cid, "paid": True, "is_boss": True, "name": "BOSS MUTABAZI"})
        save(UF, us)
        return "Thank you Boss. This phone is now BOSS. Repair Bot PRO FREE forever."
    if t.startswith("JULIUS196 GIFT"):
        parts = t.split()
        days = 30
        if len(parts) >= 3:
            try: days = int(parts[2])
            except: days = 30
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
    p += ".header{position:fixed;top:0;left:0;right:0;background:#111827;color:white;display:flex;align-items:center;padding:12px 14px;gap:12px;z-index:10}"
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
    p += "<div class='header'><div class='av'>X</div><div><h1>Julius Repair Bot PRO</h1><p>All Electronics + Boards + Music + Arduino</p><span class='online' id='welcomeLine'>Online - Master Technician</span></div><button id='installBtn' class='installBtn' style='display:none' onclick='installApp()'>Install App</button></div>"
    p += "<div class='wrap'>"
    p += "<div class='login' id='loginBox'><b>Welcome! Who are you?</b><br><small>Enter once, Julius will remember you + your chats</small>"
    p += "<input id='custName' placeholder='Your Full Name'>"
    p += "<input id='custEmail' placeholder='Your Email'>"
    p += "<button class='loginBtn' onclick='saveCustomer()'>Start Repair - Save Me</button></div>"
    p += "<div class='warn'>Safety: Battery swollen / smoking / TV / Microwave / Fridge high voltage - DO NOT OPEN.</div>"
    p += "<div id='c'></div>"
    p += "<div class='chips'><button class='chip' onclick=\"quick('My phone has no power. Tecno Spark')\">No Power</button>"
    p += "<button class='chip' onclick=\"quick('My phone is not charging')\">Not Charging</button>"
    p += "<button class='chip' onclick=\"quick('My Yamaha keyboard has no sound, one key not working')\">Keyboard No Sound</button>"
    p += "<button class='chip' onclick=\"quick('My amplifier has humming noise')\">Amplifier Hum</button>"
    p += "<button class='chip' onclick=\"quick('Design Arduino automatic water pump project with circuit and code')\">Arduino Project</button>"
    p += "<button class='chip' onclick=\"quick('My TV power board is dead, how to test SMPS board with multimeter')\">Power Board</button></div>"
    p += "<div class='pay'><b style='color:#f97316'>Scan Photo - See Problem + Solution</b><br><small>Take photo of broken phone, board, keyboard, TV - Julius will SEE it</small>"
    p += "<input type='file' id='photoInput' accept='image/*' onchange='previewRepairPhoto(event)'>"
    p += "<img id='photoPreview' style='width:100%;border-radius:12px;display:none;margin-top:8px'>"
    p += "<input id='photoQ' placeholder='What is wrong? e.g. What is broken in this photo?'>"
    p += "<button class='payBtn' onclick='scanPhoto()'>Scan Photo - Diagnose FREE</button><p id='photoStatus' style='font-size:13px;color:#666'></p></div>"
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
    p += "function previewRepairPhoto(e){let f=e.target.files[0];if(!f)return;let r=new FileReader();r.onload=function(ev){let img2=new Image();img2.onload=function(){let cv=document.createElement('canvas');let w=img2.width;let h=img2.height;let max=1024;if(w>max){h=h*max/w;w=max;}if(h>max){w=w*max/h;h=max;}cv.width=w;cv.height=h;cv.getContext('2d').drawImage(img2,0,0,w,h);REPAIR_PHOTO=cv.toDataURL('image/jpeg',0.7);let img=document.getElementById('photoPreview');img.src=REPAIR_PHOTO;img.style.display='block';document.getElementById('photoStatus').textContent='Photo ready, small and clear. Now tap Scan Photo.';};img2.src=ev.target.result;};r.readAsDataURL(f);}"
    p += "async function scanPhoto(){if(!custName){alert('Enter your Name + Email first at top');return;}if(!REPAIR_PHOTO){alert('Choose photo first');return;}let q=document.getElementById('photoQ').value.trim();if(!q)q='What is broken in this photo? Give cause, fix steps, tools, parts + UGX, when to go to fundi.';addMsg('Photo sent: '+q,'english',true);document.getElementById('photoStatus').textContent='Julius is looking at your photo...';try{let r=await fetch('/api/photo',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({image:REPAIR_PHOTO,question:q,customer_id:cid,name:custName,email:custEmail})});let j=await r.json();if(j.reply){addMsg(j.reply,'english',false);speak(j.reply);}else{addMsg('Photo server busy. Try again in 10 seconds.','english',false);}}catch(e){addMsg('Server is waking up, JULIUS. Wait 20 seconds and tap Scan again.','english',false);}}"
    p += "function updateWelcome(){if(custName){document.getElementById('welcomeLine').textContent='Welcome back, '+custName;document.getElementById('loginBox').style.display='none';}}"
    p += "async function saveCustomer(){let n=document.getElementById('custName').value.trim();let e=document.getElementById('custEmail').value.trim().toLowerCase();"
    p += "if(!n||!e||!e.includes('@')){alert('Enter your Name + Valid Email');return;}"
    p += "custName=n;custEmail=e;localStorage.setItem('j_name',n);localStorage.setItem('j_email',e);"
    p += "let r=await fetch('/api/login',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name:n,email:e})});let j=await r.json();cid=j.customer_id;localStorage.setItem('j',cid);"
    p += "updateWelcome();loadHistory();addMsg('Welcome '+n+'! I have saved you by email '+e+'. I will remember all your chats. What do you want to fix today?','english',false);}"
    p += "async function loadHistory(){if(!cid)return;try{let r=await fetch('/api/history?customer_id='+encodeURIComponent(cid));let j=await r.json();if(j.history&&j.history.length>0){document.getElementById('c').innerHTML='';j.history.forEach(h=>{addMsg(h.text,'english',h.who=='user');});}}catch(e){}}"
    p += "function speak(txt){try{let u=new SpeechSynthesisUtterance(txt);u.lang='en-US';u.rate=0.9;speechSynthesis.cancel();speechSynthesis.speak(u);}catch(e){}}"
    p += "function addMsg(t,lg,isUser){let c=document.getElementById('c');let row=document.createElement('div');row.className='row '+(isUser?'user':'ai');"
    p += "if(!isUser){let av=document.createElement('div');av.className='mini';av.textContent='J';row.appendChild(av);}"
    p += "let b=document.createElement('div');b.className='bubble';b.textContent=t;"
    p += "if(!isUser){let vb=document.createElement('button');vb.className='voice';vb.textContent='Voice';vb.onclick=function(){speak(t);};b.appendChild(document.createElement('br'));b.appendChild(vb);}"
    p += "row.appendChild(b);c.appendChild(row);window.scrollTo(0,document.body.scrollHeight);}"
    p += "function quick(txt){if(!custName){alert('Enter your Name + Email first at top');return;}document.getElementById('i').value=txt;s();}"
    p += "async function s(){if(!custName){alert('Enter your Name + Email first at top - Julius needs to know you');document.getElementById('loginBox').scrollIntoView();return;}"
    p += "let i=document.getElementById('i');let t=i.value.trim();if(!t)return;addMsg(t,'english',true);i.value='';"
    p += "let row=document.createElement('div');row.id='thinking';row.className='row ai';"
    p += "row.innerHTML='<div class=\"mini\">J</div><div class=\"bubble\"><div class=\"think\"><span>Julius is diagnosing</span><span class=\"dot\"></span><span class=\"dot\"></span><span class=\"dot\"></span></div></div>';"
    p += "document.getElementById('c').appendChild(row);window.scrollTo(0,document.body.scrollHeight);"
    p += "try{let r=await fetch('/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({text:t,customer_id:cid,name:custName,email:custEmail})});"
    p += "let j=await r.json();let th=document.getElementById('thinking');if(th)th.remove();if(j.reply){addMsg(j.reply,'english',false);speak(j.reply);}else{addMsg('Server busy, try again.','english',false);}}catch(e){let th=document.getElementById('thinking');if(th)th.remove();addMsg('Server was sleeping, JULIUS. Tap Send again now, it is awake and will answer.','english',false);}}"
    p += "async function pay(){try{let v=document.getElementById('v').value;let r=await fetch('/api/pay',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({code:v,customer_id:cid})});let j=await r.json();alert(j.thank_you||'Wrong code');}catch(e){alert('Server waking up, wait 30 seconds and try again');}}"
    p += "async function autoPay(){let tx=document.getElementById('tx').value;let plan=document.getElementById('plan').value;if(!tx){alert('Enter MoMo Transaction ID');return;}let r=await fetch('/api/auto-pay',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({tx:tx,plan:plan,customer_id:cid})});let j=await r.json();alert(j.message||j.error);}"
    p += "function listen(){try{let R=new (window.SpeechRecognition||window.webkitSpeechRecognition)();R.lang='en-US';R.onresult=function(e){document.getElementById('i').value=e.results[0][0].transcript;s();};R.start();}catch(e){alert('Mic not supported');}}"
    p += "if(custName&&custEmail){document.getElementById('custName').value=custName;document.getElementById('custEmail').value=custEmail;if(!cid){fetch('/api/login',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name:custName,email:custEmail})}).then(r=>r.json()).then(j=>{cid=j.customer_id;localStorage.setItem('j',cid);updateWelcome();loadHistory();});}else{updateWelcome();loadHistory();}}"
    p += "else{addMsg('Hello! I am Julius Repair Bot PRO. Enter your Name + Email at top, I will remember you + all your chats. I fix ALL: Phones, Laptops, TVs, Boards, Keyboards, Guitars, Amplifiers, AND design Arduino circuits + code. You have 10 FREE diagnoses.','english',false);}</script></body></html>"
    return p
@app.route("/health")
def health():
    return jsonify({"status": "ok"})
@app.route("/api/check-key")
def check():
    if not K:
        return jsonify({"has_key": "NO"})
    for m in MODELS:
        try:
            hd = {"Authorization": "Bearer " + K, "Content-Type": "application/json"}
            pl = {"model": m, "messages": [{"role": "user", "content": "hi"}], "max_tokens": 5}
            r = requests.post("https://api.groq.com/openai/v1/chat/completions", headers=hd, json=pl, timeout=15)
            j = r.json()
            if "choices" in j:
                return jsonify({"has_key": "YES", "test": "GROQ WORKING", "model": m})
        except: continue
    return jsonify({"has_key": "YES", "test": "GROQ FAILED"})
@app.route("/api/login", methods=["POST"])
def login():
    d = request.get_json() or {}
    name = d.get("name", "").strip()
    email = d.get("email", "").strip().lower()
    if not name or not email or "@" not in email:
        return jsonify({"error": "Name + valid Email needed"}), 400
    cid = clean_id(email)
    us = load(UF, [])
    f = False
    for c in us:
        if c["id"] == cid:
            c["name"] = name
            c["email"] = email
            c["lastSeen"] = datetime.now().strftime("%Y-%m-%d %H:%M")
            f = True
    if not f:
        us.append({"id": cid, "name": name, "email": email, "paid": False, "is_boss": False, "chats": 0, "lastSeen": datetime.now().strftime("%Y-%m-%d %H:%M")})
    save(UF, us)
    return jsonify({"ok": True, "customer_id": cid, "name": name, "email": email, "message": "Welcome back " + name})
@app.route("/api/history", methods=["GET"])
def history():
    cid = request.args.get("customer_id", "C1")
    ch = load(CF, {})
    return jsonify({"ok": True, "history": ch.get(cid, [])[-30:]})
@app.route("/api/photo", methods=["POST"])
def photo():
    d = request.get_json() or {}
    image = d.get("image", "")
    question = d.get("question", "What is broken in this photo?").strip()
    cid = d.get("customer_id", "C1")
    email = d.get("email", "").strip().lower()
    if email:
        cid = clean_id(email)
    if not image:
        return jsonify({"reply": "Please choose a photo first, JULIUS.", "lang": "english"})
    if not K:
        return jsonify({"reply": "Owner has not added GROQ_API_KEY in Render.", "lang": "english"})
    hd = {"Authorization": "Bearer " + K, "Content-Type": "application/json"}
    pl = {"model": "meta-llama/llama-4-maverick-17b-128e-instruct", "messages": [{"role": "user", "content": [{"type": "text", "text": prompt() + " Look at this photo. Question: " + question + " Give: 1. WHAT YOU SEE 2. LIKELY CAUSE 3. CHECK FIRST 4. TOOLS 5. PARTS + UGX 6. STEP-BY-STEP 7. SAFETY. English only."}, {"type": "image_url", "image_url": {"url": image}}]}], "temperature": 0.5, "max_tokens": 1200}
    try:
        r = requests.post("https://api.groq.com/openai/v1/chat/completions", headers=hd, json=pl, timeout=60)
        j = r.json()
        if "choices" not in j:
            pl["model"] = "meta-llama/llama-4-scout-17b-16e-instruct"
            r = requests.post("https://api.groq.com/openai/v1/chat/completions", headers=hd, json=pl, timeout=60)
            j = r.json()
        if "choices" in j:
            reply = j["choices"][0]["message"]["content"]
            ch = load(CF, {})
            if cid not in ch:
                ch[cid] = []
            ch[cid].append({"who": "user", "text": "[PHOTO] " + question})
            ch[cid].append({"who": "ai", "text": reply})
            save(CF, ch)
            return jsonify({"reply": reply, "lang": "english"})
        return jsonify({"reply": "I cannot see this photo clearly. Try another photo, clearer, with light, close to the broken part.", "lang": "english"})
    except: return jsonify({"reply": "Photo AI is tired. Try again in 10 seconds.", "lang": "english"})
@app.route("/api/chat", methods=["POST"])
def chat():
    d = request.get_json() or {}
    txt = d.get("text", "").strip()
    name = d.get("name", "").strip()
    email = d.get("email", "").strip().lower()
    cid = d.get("customer_id", "C1")
    if email:
        cid = clean_id(email)
        us = load(UF, [])
        f = False
        for c in us:
            if c["id"] == cid:
                if name:
                    c["name"] = name
                c["email"] = email
                c["lastSeen"] = datetime.now().strftime("%Y-%m-%d %H:%M")
                f = True
        if not f:
            us.append({"id": cid, "name": name or "Customer", "email": email, "paid": False, "is_boss": False, "chats": 0, "lastSeen": datetime.now().strftime("%Y-%m-%d %H:%M")})
        save(UF, us)
    if not txt:
        return jsonify({"error": "Empty"}), 400
    if txt.upper().startswith("JULIUS196"):
        res = master_cmd(txt, cid)
        if res:
            return jsonify({"reply": res, "lang": "english"})
    ch = load(CF, {})
    uc = 0
    for m in ch.get(cid, []):
        if m["who"] == "user":
            uc += 1
    us = load(UF, [])
    paid = False
    cust_name = name or ""
    for c in us:
        if c["id"] == cid and c.get("paid"):
            paid = True
        if c["id"] == cid and c.get("name"):
            cust_name = c.get("name")
    if uc >= FREE_LIMIT and not paid:
        msg = "Thank you " + cust_name + ". Your 10 FREE diagnoses are finished. Send 500 to 0794685901 MTN MoMo Name MUTABAZI Copy Transaction ID and click I Have Paid to unlock automatically."
        return jsonify({"reply": msg, "lang": "english", "need_pay": True})
    rp = brain(txt, cid, cust_name)
    if cid not in ch:
        ch[cid] = []
    ch[cid].append({"who": "user", "text": txt})
    ch[cid].append({"who": "ai", "text": rp})
    save(CF, ch)
    us = load(UF, [])
    for c in us:
        if c["id"] == cid:
            c["chats"] = c.get("chats", 0) + 1
            c["lastSeen"] = datetime.now().strftime("%Y-%m-%d %H:%M")
    save(UF, us)
    left = FREE_LIMIT - (uc + 1)
    if left >= 0 and not paid:
        rp = rp + "\n\nFree diagnoses left: " + str(left) + " - " + cust_name
    return jsonify({"reply": rp, "lang": "english"})
@app.route("/api/auto-pay", methods=["POST"])
def auto_pay():
    d = request.get_json() or {}
    tx = d.get("tx", "").strip()
    plan = d.get("plan", "JULIUS-500").strip().upper()
    cid = d.get("customer_id", "C1")
    if not tx or len(tx) < 5:
        return jsonify({"error": "Enter valid MoMo Transaction ID"}), 400
    pays = load(PF, [])
    for p in pays:
        if p["tx"] == tx:
            return jsonify({"error": "This Transaction ID already used."}), 400
    new_code = make_code(plan)
    pays.append({"tx": tx, "code": new_code, "plan": plan, "cid": cid, "time": datetime.now().strftime("%Y-%m-%d %H:%M")})
    save(PF, pays)
    us = load(UF, [])
    f = False
    for c in us:
        if c["id"] == cid:
            c["paid"] = True
            f = True
    if not f:
        us.append({"id": cid, "paid": True, "name": "", "email": ""})
    save(UF, us)
    return jsonify({"ok": True, "code": new_code, "message": "Thank you! Payment received. Your Auto Voucher is " + new_code + " You are unlocked now."})
@app.route("/api/pay", methods=["POST"])
def pay():
    d = request.get_json() or {}
    code = d.get("code", "").strip().upper()
    cid = d.get("customer_id", "C1")
    if code in MASTER_CODES:
        us = load(UF, [])
        f = False
        for c in us:
            if c["id"] == cid:
                c["paid"] = True
                c["is_boss"] = True
                f = True
        if not f:
            us.append({"id": cid, "paid": True, "is_boss": True, "name": "BOSS", "email": ""})
        save(UF, us)
        return jsonify({"ok": True, "days": 3650, "thank_you": "Thank you Boss Master Unlocked Forever"})
    if code.startswith("GIFT-"):
        gifts = load(GF, [])
        for g in gifts:
            if g["code"] == code and not g["used"]:
                g["used"] = True
                g["by"] = cid
                save(GF, gifts)
                us = load(UF, [])
                f = False
                for c in us:
                    if c["id"] == cid:
                        c["paid"] = True
                        f = True
                if not f:
                    us.append({"id": cid, "paid": True, "name": "GIFT CUSTOMER", "email": ""})
                save(UF, us)
                return jsonify({"ok": True, "days": g["days"], "thank_you": "Thank you! Gift Accepted. You have " + str(g["days"]) + " DAYS FREE."})
        return jsonify({"ok": False}), 400
    if code not in V:
        pays = load(PF, [])
        for p in pays:
            if p["code"] == code:
                us = load(UF, [])
                f = False
                for c in us:
                    if c["id"] == cid:
                        c["paid"] = True
                        f = True
                if not f:
                    us.append({"id": cid, "paid": True, "name": "", "email": ""})
                save(UF, us)
                return jsonify({"ok": True, "days": 1, "thank_you": "Thank you Auto Voucher Accepted You are unlocked"})
        return jsonify({"ok": False}), 400
    us = load(UF, [])
    f = False
    for c in us:
        if c["id"] == cid:
            c["paid"] = True
            f = True
    if not f:
        us.append({"id": cid, "paid": True, "name": "", "email": ""})
    save(UF, us)
    return jsonify({"ok": True, "days": V[code], "thank_you": "Thank you You got " + code + " You are unlocked"})
@app.route("/api/admin", methods=["POST"])
def admin():
    d = request.get_json() or {}
    if d.get("code", "") not in MASTER_CODES:
        return jsonify({"ok": False}), 403
    return jsonify({"ok": True, "customers": load(UF, []), "payments": load(PF, []), "gifts": load(GF, []), "chats": load(CF, {})})
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))