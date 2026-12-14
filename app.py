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
    try:
        r.headers["Access-Control-Allow-Origin"] = "*"
        r.headers["Access-Control-Allow-Headers"] = "Content-Type"
        r.headers["Access-Control-Allow-Methods"] = "GET,POST,OPTIONS"
    except:
        pass
    return r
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
def clean_id(e):
    s = e.strip().lower().replace("@", "_").replace(".", "_").replace(" ", "_")
    return s if s else "C1"
def offline_fix(txt):
    t = txt.lower()
    if "no power" in t or "not turning" in t or "dead" in t or "no light" in t or "wont turn" in t or "will not turn" in t:
        return "1. LIKELY CAUSE: Battery dead, charging board dead, power button broken, or power supply board (SMPS) dead, or motherboard short. 2. CHECK FIRST: Try another original charger and cable. Hold power button 15 seconds. Check if charger gets warm. Check if phone vibrates or shows logo. Check charging port for dust. 3. TOOLS: Screwdriver set, multimeter, tweezers, another charger, toothbrush. 4. PARTS + UGX: Charger 15000, Cable 5000, Battery 30000 to 60000, Charging board 15000 to 25000, Power button flex 10000 to 20000, SMPS board for TV 40000 to 80000. 5. STEP-BY-STEP: Step 1 - Try new charger 10 minutes. Step 2 - Clean charging port gently with toothbrush. Step 3 - Hold Power + Volume Down 15 seconds. Step 4 - Open phone, disconnect battery, reconnect after 1 minute. Step 5 - Test battery with multimeter, should be 3.7 to 4.2 volts. If 0 volts, battery dead, replace. Step 6 - Test charging port voltage, should be 5 volts. If 0, change charging board. Step 7 - For TV: Test SMPS output 12V and 5V, if 0, change capacitors or SMPS board. 6. CIRCUIT/WIRING: Battery + to board B+ test point, Battery - to GND. Charging port VBUS to charging IC input. 7. SAFETY WARNING: STOP if battery swollen, smoking, hot, or smells. Do not open TV, Microwave, Fridge - high voltage inside can kill. Unplug before opening. 8. IF NOT FIXED: Bring to fundi, tell him: Power board dead, battery tested, charging tested."
    if "charg" in t:
        return "1. LIKELY CAUSE: Charger fake, cable broken, charging port dirty or broken, charging IC dead, or battery dead. 2. CHECK FIRST: Try another charger and cable. Clean port. Check if phone charges only when cable bent. 3. TOOLS: Toothbrush, multimeter, screwdriver, another charger. 4. PARTS + UGX: Cable 5000, Charger 15000, Charging port 15000 to 25000, Charging board 15000 to 30000, Charging IC 20000 to 40000. 5. STEP-BY-STEP: Step 1 - Try new cable and charger. Step 2 - Clean port with toothbrush, no water. Step 3 - Test charger output with multimeter, should be 5.0 to 5.2 volts. Step 4 - Open phone, check charging flex cable, if torn, replace. Step 5 - Test port pins, if one pin bent, change port. Step 6 - If still not charging, charging IC is dead, needs fundi with hot air station. 6. CIRCUIT/WIRING: Charger 5V to VBUS pin, VBUS to charging IC, IC output to battery + . GND to board GND. 7. SAFETY WARNING: Do not use wet charger. Do not charge swollen battery. STOP if phone gets very hot. 8. IF NOT FIXED: Change charging board, if still not, IC problem."
    if "no sound" in t or "keyboard" in t or "key" in t or "piano" in t:
        return "1. LIKELY CAUSE: Volume low, headphones stuck, speaker wire broken, amplifier IC dead, or one key rubber contact dirty, or keyboard power adapter dead. 2. CHECK FIRST: Turn volume up. Try headphones. Try another key. Try another speaker. Check adapter light. 3. TOOLS: Screwdriver, contact cleaner, multimeter, another speaker. 4. PARTS + UGX: Speaker 20000 to 40000, Key rubber contact 10000, Adapter 20000 to 35000, Amplifier IC 15000 to 30000, Headphone jack 8000. 5. STEP-BY-STEP: Step 1 - Check volume and mute button. Step 2 - Plug headphones, if sound in headphones, speaker is dead. Step 3 - Open keyboard, clean rubber contacts under keys with soft dry cloth. Step 4 - Check speaker wires, if broken, solder red to +, black to -. Step 5 - Test adapter output, should be 12V or 9V as written on adapter. If 0, change adapter. Step 6 - If one key only not working, change that rubber contact. 6. CIRCUIT/WIRING: Speaker + to amplifier output +, Speaker - to amplifier GND. Key matrix rows to main board. 7. SAFETY WARNING: Unplug power before opening keyboard. Do not touch amplifier capacitors, they hold power. 8. IF NOT FIXED: Amplifier IC or main board needs fundi."
    if "hum" in t or "amplifier" in t or "noise" in t or "humming" in t:
        return "1. LIKELY CAUSE: Ground wire loose, big power capacitors dry, cable bad, or mixer ground problem. 2. CHECK FIRST: Try another cable. Try another socket. Disconnect mixer, does hum stop? 3. TOOLS: Screwdriver, soldering iron, multimeter. 4. PARTS + UGX: Capacitor 5000 to 15000 each, Cable 10000, Ground wire 3000, Volume potentiometer 8000. 5. STEP-BY-STEP: Step 1 - Change input cable. Step 2 - Check ground wire inside amplifier, tighten all screws. Step 3 - Open amplifier, look for swollen capacitors on power supply board, if top is bulged, change them same value. Step 4 - Clean volume potentiometer with contact cleaner, turn 20 times. Step 5 - Test with no input, if hum stays, power supply problem. If hum goes, input cable problem. 6. CIRCUIT/WIRING: Mains Live to transformer, Transformer to bridge diode, Bridge to big capacitors, Capacitors to amplifier board +V, GND, -V. 7. SAFETY WARNING: Unplug before opening. Big capacitors hold power, discharge with screwdriver across terminals with care, or wait 10 minutes. 8. IF NOT FIXED: Power transformer or amplifier IC needs fundi."
    if "tv" in t and ("power" in t or "dead" in t or "no" in t):
        return "1. LIKELY CAUSE: SMPS power supply board dead, blown fuse, swollen capacitors, or backlight driver dead. 2. CHECK FIRST: Check power cable, try another socket, check standby light. If standby light blinks, power board problem. If no light at all, fuse or SMPS dead. 3. TOOLS: Screwdriver, multimeter, soldering iron. 4. PARTS + UGX: Fuse 2000, Capacitors 5000 to 15000, SMPS board 50000 to 90000, Backlight LED strip 30000 to 60000. 5. STEP-BY-STEP: Step 1 - Unplug 5 minutes, plug again. Step 2 - Open back cover, check fuse near power input, if black, change same value. Step 3 - Look for swollen capacitors on SMPS board, change same uF and voltage. Step 4 - Test SMPS outputs with multimeter: 5V standby, 12V, 24V. If 0, SMPS dead. Step 5 - If TV has sound but no picture, shine torch on screen, if you see faint picture, backlight dead. 6. CIRCUIT/WIRING: Mains to fuse, Fuse to bridge, Bridge to SMPS transformer, SMPS to main board 12V and 5V, Main board to T-Con board, T-Con to panel. 7. SAFETY WARNING: STOP - TV has high voltage, even when unplugged, capacitors hold 300V. Do not touch SMPS board if you are not trained. Do not open if you see burn. 8. IF NOT FIXED: Bring to fundi, say SMPS tested, fuse tested."
    if "arduino" in t or "water pump" in t or "design" in t or "automatic" in t:
        return "1. PROJECT NAME: Automatic Water Pump With Water Level Sensor. 2. COMPONENTS + UGX: Arduino Uno 45000, Relay module 1 channel 10000, Water level sensor 15000, DC Water pump 12V 30000, Jumper wires 5000, 12V adapter 15000, Breadboard 8000, Pipe 5000. Total about 123000 UGX. 3. WIRING Pin-to-Pin: Water Sensor VCC to Arduino 5V, Water Sensor GND to Arduino GND, Water Sensor Signal to Arduino A0. Relay VCC to Arduino 5V, Relay GND to Arduino GND, Relay IN to Arduino D7. Pump + to Relay NO, Pump - to Battery - / Adapter -. Relay COM to Battery + / Adapter +. 4. CIRCUIT DIAGRAM TEXT: [Sensor] - A0 - [Arduino Uno] - D7 - [Relay] - [Pump] - [Tank]. When water low, sensor reads low, Arduino turns relay ON, pump starts. When water high, sensor reads high, Arduino turns relay OFF, pump stops. 5. FULL ARDUINO CODE: int sensor = A0; int relay = 7; void setup(){ Serial.begin(9600); pinMode(relay, OUTPUT); digitalWrite(relay, LOW); } void loop(){ int v = analogRead(sensor); Serial.println(v); if(v < 500){ digitalWrite(relay, HIGH); Serial.println('Pump ON - Water Low'); } else { digitalWrite(relay, LOW); Serial.println('Pump OFF - Water Full'); } delay(1000); } 6. HOW TO TEST: Step 1 - Upload code. Step 2 - Put sensor in dry cup, pump should start. Step 3 - Put sensor in water cup, pump should stop. Step 4 - Check Serial Monitor, values should change. 7. TROUBLESHOOTING: If pump never stops, sensor is upside down or threshold too low, change 500 to 600. If relay clicks but pump not run, check 12V adapter. If Arduino resets, use separate power for pump. 8. SAFETY: Do not put Arduino in water. Keep 12V away from water. Use relay, never connect pump directly to Arduino."
    if "fridge" in t or "refrigerator" in t:
        return "1. LIKELY CAUSE: Thermostat dead, compressor relay dead, gas low, or door seal leaking. 2. CHECK FIRST: Check if fridge light works, if compressor hums, if back is hot. 3. TOOLS: Screwdriver, multimeter. 4. PARTS + UGX: Thermostat 25000 to 40000, Relay 15000, Fan 30000. 5. STEP-BY-STEP: Clean back coils. Check thermostat setting. If compressor clicks every 2 minutes, relay dead. 6. SAFETY WARNING: STOP - Fridge has high voltage and gas. Do not open compressor. Call fundi for gas. 7. IF NOT FIXED: Call fundi, say compressor tested."
    if "speaker" in t or "sound" in t:
        return "1. LIKELY CAUSE: Speaker coil burnt, wire broken, amplifier IC dead, or Bluetooth module dead. 2. CHECK FIRST: Try AUX cable, try Bluetooth, try another phone. 3. TOOLS: Screwdriver, multimeter. 4. PARTS + UGX: Speaker 20000 to 50000, Amplifier IC 15000 to 30000. 5. STEP-BY-STEP: Test speaker with 1.5V battery, if it clicks, speaker is good, amplifier is bad. If no click, speaker dead. Check wires. 6. SAFETY: Unplug before opening. 7. IF NOT FIXED: Amplifier needs fundi."
    return "1. LIKELY CAUSE: I need brand and model to be exact. Tell me brand, model, what happened before it broke. 2. CHECK FIRST: Check power, charger, cables, and if it gets hot, smells, or makes sound. 3. TOOLS: Screwdriver set, multimeter, charger, toothbrush. 4. PARTS + UGX: Depends on part: Charger 15000, Battery 30000 to 60000, Board 25000 to 60000, Speaker 20000 to 40000, Capacitor 5000 to 15000. 5. STEP-BY-STEP: Step 1 - Tell me brand + model + what happened. Step 2 - Try another charger and cable. Step 3 - Clean ports with toothbrush. Step 4 - Check for water damage, burn smell, swollen battery. Step 5 - Open if safe, check loose wires, swollen capacitors, burnt IC. Step 6 - Test with multimeter: Battery 3.7 to 4.2V, Charger 5V, Adapter as written. 6. CIRCUIT/WIRING: Power input to power board, power board to main board, main board to display / speaker / motor. 7. SAFETY WARNING: If battery swollen or smoking, STOP, do not open. If TV, Microwave, Fridge, do not open, high voltage can kill. 8. IF NOT FIXED: Tell me what you checked, brand, model, and I will guide deeper like engineer."
def prompt():
    return """You are JULIUS REPAIR BOT PRO, Master Technician + Electronics Engineer in Kabale, Uganda. SUPER SMART. You know ALL:
1. ALL ELECTRONICS: Phones (Tecno, Samsung, Infinix, Itel, iPhone), Laptops, TVs, Radios, Speakers, Chargers, Solar, Inverters, Fridges, Fans, Microwaves, CCTV, Printers.
2. ALL BOARDS: Power Supply Board (SMPS), Motherboard, Charging Board, Amplifier Board, Inverter Board, LED Driver, T-Con, Main Board, PCB. Know IC numbers, diode values, test points, multimeter testing, short circuit finding, MOSFET/capacitor/diode/IC replacement.
3. MUSICAL INSTRUMENTS: Keyboards/Piano (Yamaha, Casio), Electric Guitar, Bass, Amplifier, Mixer, Equalizer, Microphone, Speaker Box, Crossover.
4. CIRCUIT DESIGN + ARDUINO: Arduino Uno, Nano, ESP32, ESP8266, Raspberry Pi. If user says Design..., give PROJECT NAME, COMPONENTS + price UGX, WIRING Pin-to-Pin, CIRCUIT DIAGRAM text, FULL ARDUINO CODE, HOW TO TEST, TROUBLESHOOTING.
ALWAYS format: 1. LIKELY CAUSE 2. CHECK FIRST 3. TOOLS 4. PARTS + UGX 5. STEP-BY-STEP 6. CIRCUIT/WIRING 7. CODE (if Arduino) 8. SAFETY WARNING (STOP if battery swollen/smoking, TV/Microwave/Fridge high voltage) 9. IF NOT FIXED
Be deep, think like engineer. Ask Brand + Model if not given. Explain for beginner + technician. Reply ONLY in English. NEVER mix other languages.
"""
def brain(txt, cid, name):
    if not K:
        return offline_fix(txt) + "\n\nNote: GROQ key missing, I used offline knowledge, JULIUS. Add GROQ key for deeper answer."
    hs = load(CF, {}).get(cid, [])[-8:]
    ms = [{"role": "system", "content": prompt() + " Customer name is " + name + ". Greet them by name sometimes."}]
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
        except:
            continue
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
    html = """<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Julius Repair Bot PRO</title><link rel="manifest" href="/manifest.json"><meta name="theme-color" content="#f97316"><style>*{box-sizing:border-box}body{margin:0;font-family:Arial;background:#fff7ed}.header{position:fixed;top:0;left:0;right:0;background:#111827;color:white;display:flex;align-items:center;padding:12px 14px;gap:12px;z-index:10;box-shadow:0 4px 15px rgba(0,0,0,0.3)}.av{width:48px;height:48px;background:linear-gradient(135deg,#f97316,#eab308);border-radius:14px;display:flex;align-items:center;justify-content:center;font-size:26px}.header h1{margin:0;font-size:17px}.header p{margin:2px 0 0;font-size:12px;color:#fed7aa}.online{color:#22c55e;font-size:12px}.installBtn{background:#22c55e;color:white;border:none;padding:8px 12px;border-radius:20px;cursor:pointer;font-weight:bold;margin-left:auto}.wrap{padding:82px 10px 150px 10px;max-width:650px;margin:0 auto}.login{background:white;padding:14px;border-radius:16px;box-shadow:0 2px 10px rgba(0,0,0,0.1);margin-bottom:10px}.login input{width:100%;padding:11px;margin:5px 0;border-radius:10px;border:1px solid #ddd}.loginBtn{width:100%;padding:12px;border:none;border-radius:12px;background:#111827;color:white;font-weight:bold;cursor:pointer}.row{display:flex;gap:8px;margin:10px 0;align-items:flex-end}.row.user{justify-content:flex-end}.row.ai{justify-content:flex-start}.mini{width:32px;height:32px;min-width:32px;background:linear-gradient(135deg,#f97316,#eab308);border-radius:50%;display:flex;align-items:center;justify-content:center;color:white;font-weight:bold;font-size:14px}.bubble{max-width:84%;padding:12px 14px;border-radius:18px;font-size:15px;line-height:1.6;white-space:pre-wrap;word-break:break-word}.user .bubble{background:#f97316;color:white;border-bottom-right-radius:4px}.ai .bubble{background:white;color:#111;box-shadow:0 2px 10px rgba(0,0,0,0.1);border-bottom-left-radius:4px}.voice{margin-top:8px;background:#fff7ed;border:none;padding:6px 12px;border-radius:20px;cursor:pointer;font-size:12px}.chips{display:flex;gap:6px;flex-wrap:wrap;margin:8px 0}.chip{background:white;border:1px solid #fed7aa;padding:7px 12px;border-radius:20px;cursor:pointer;font-size:13px}.think{display:flex;gap:4px;align-items:center}.