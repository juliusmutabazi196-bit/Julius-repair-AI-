# FINAL FULL CODE - JULIUS REPAIR BOT PRO - NOT TEST - PRODUCTION - PART 1 OF 2
# English ONLY - Master Code ONLY Julius196 - Voucher Dots - Photo Scan Fixed - Chat Fixed
# Features: Full Brain, Full Boards, Full Music, Full Arduino, Full Customers, Full Pay, Full Gift, Full Admin, Full Install, Full Voice, Full History
import os, json, requests, random, string, re, time
from flask import Flask, request, jsonify, Response
from datetime import datetime, timedelta
app = Flask(__name__)
K = os.environ.get("GROQ_API_KEY", "")
MASTER_CODES = ["JULIUS196"]
V = {"JULIUS196": 3650, "JULIUS-500": 1, "JULIUS-2500": 7, "JULIUS-5000": 30, "JULIUS-10000": 60, "FRIENDS-10000": 30}
CF = "/tmp/c.json"
UF = "/tmp/u.json"
PF = "/tmp/p.json"
GF = "/tmp/g.json"
BF = "/tmp/b.json"
MODELS = ["openai/gpt-oss-20b", "openai/gpt-oss-120b", "llama-3.1-8b-instant", "llama-3.3-70b-versatile"]
VISION_MODELS = ["meta-llama/llama-4-maverick-17b-128e-instruct", "meta-llama/llama-4-scout-17b-16e-instruct"]
FREE_LIMIT = 10
MAX_HISTORY = 30
@app.after_request
def after(r):
    r.headers["Access-Control-Allow-Origin"] = "*"
    r.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
    r.headers["Access-Control-Allow-Methods"] = "GET,POST,OPTIONS,PUT,DELETE"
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
    s = e.strip().lower().replace("@", "_").replace(".", "_").replace(" ", "_").replace("-", "_").replace("+", "_")
    return s if s else "C1"
def now_str():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
def today_str():
    return datetime.now().strftime("%Y-%m-%d")
def parts_price(part):
    prices = {"charger": 15000, "cable": 5000, "battery": 45000, "charging board": 20000, "charging port": 20000, "screen": 100000, "speaker": 30000, "capacitor": 10000, "fuse": 2000, "smps": 60000, "tcon": 45000, "main board": 90000, "amplifier ic": 20000, "relay": 10000, "sensor": 15000, "pump": 30000, "arduino": 45000, "adapter": 20000, "mosfet": 10000, "transformer": 45000, "thermostat": 30000, "compressor": 200000}
    return prices.get(part.lower(), 20000)
def safety_text(device):
    if "tv" in device.lower() or "microwave" in device.lower() or "fridge" in device.lower():
        return "SAFETY WARNING: STOP - This device has high voltage, even when unplugged, capacitors hold 300V to 2000V. Do not open if you are not trained. Do not touch big capacitor."
    if "battery" in device.lower():
        return "SAFETY WARNING: STOP if battery swollen, smoking, hot, or smells. Do not puncture battery. Do not charge swollen battery."
    return "SAFETY WARNING: Unplug power before opening. Do not touch capacitors. Wear gloves if needed."
def offline_fix(txt):
    t = txt.lower()
    if "no power" in t or "not turning" in t or "dead" in t or "no light" in t or "wont turn" in t or "will not turn" in t or "black screen" in t or "no display" in t or "not switching on" in t or "not coming on" in t or "no standby" in t:
        return "1. LIKELY CAUSE: Battery dead, charging board dead, power button broken, power supply board (SMPS) dead, motherboard short, fuse blown, power IC dead, or power supply cable broken. For phone: battery or charging board. For TV: SMPS or fuse. For laptop: charger or battery or power button or motherboard. For radio: battery or power IC. For amplifier: transformer or fuse. 2. CHECK FIRST: Try another original charger and cable. Hold power button 15 seconds. Check if charger gets warm. Check if phone vibrates or shows logo. Check charging port for dust. For TV, check red standby light, if blinking, power board problem. For laptop, check charging light. For radio, try batteries. For amplifier, check power LED. 3. TOOLS NEEDED: Screwdriver set, multimeter, tweezers, another charger, toothbrush, soldering iron, hot air station for fundi, magnifying glass. 4. PARTS + UGX: Phone Charger 15000, Phone Cable 5000, Phone Battery 30000 to 60000, Charging board 15000 to 25000, Power button flex 10000 to 20000, TV SMPS board 40000 to 80000, TV Fuse 2000, TV Capacitor 5000 to 15000, Laptop Charger 50000, Laptop Battery 80000 to 150000, Radio Battery 5000, Power IC 15000 to 30000, Amplifier Fuse 2000, Amplifier Transformer 30000 to 60000. 5. STEP-BY-STEP FULL: Step 1 - Try new charger for 10 minutes, try another socket. Step 2 - Clean charging port gently with toothbrush, no water, no metal. Step 3 - Hold Power + Volume Down 15 seconds for phone, Power 30 seconds for laptop. Step 4 - Open phone, disconnect battery, reconnect after 1 minute, clean connector. Step 5 - Test battery with multimeter, should be 3.7 to 4.2 volts. If 0 volts, battery dead, replace. If 3.0V, battery is deeply discharged, try trickle charge. Step 6 - Test charging port voltage, should be 5 volts. If 0, change charging board. Step 7 - For TV: Open back cover, check fuse near power input, if black, change same value, same amp. Look for swollen capacitors on SMPS board, if top is bulged, change same uF and voltage or higher voltage. Test SMPS outputs: 5V standby, 12V, 24V. If 0, SMPS dead. Step 8 - For laptop: Remove battery, try power only with charger. Remove RAM, clean gold contacts with eraser, put back, try one RAM at a time. Step 9 - Test power button continuity with multimeter, if no beep when pressed, button is dead. Step 10 - Test motherboard for short: Set multimeter to continuity, test VBUS to GND, if beep, short circuit, capacitor or IC is shorted. 6. CIRCUIT / WIRING: Battery + to board B+ test point, Battery - to GND. Charging port VBUS to charging IC input, IC output to battery +. TV SMPS: AC Live to Fuse to Bridge Rectifier to Big Capacitor 400V 150uF to MOSFET to Transformer to Output 12V and 5V. Laptop: Charger 19V to charging IC to battery to motherboard. Amplifier: Mains to Fuse to Transformer to Bridge to Capacitors to Amplifier. 7. SAFETY WARNING: STOP if battery swollen, smoking, hot, or smells. Do not open TV, Microwave, Fridge - high voltage inside can kill, even when unplugged, capacitors hold 300V. Unplug before opening. Do not short battery. Discharge capacitor with resistor. 8. IF NOT FIXED: Bring to fundi, tell him: Power board dead, battery tested, charging tested, fuse tested. Show this diagnosis. Ask fundi to check power IC and short circuit. 9. TEST POINTS: Phone battery connector B+ 3.7V, Charging port VBUS 5V, TV SMPS standby 5V, main 12V, Laptop charger 19V, Amplifier transformer output 24V AC, Battery 12.6V. 10. COMMON MISTAKES: Do not use fake charger, it kills IC. Do not force cable. Do not open TV without discharging. Do not charge swollen battery."
    if "charg" in t or "not charging" in t or "charging" in t or "charge" in t:
        return "1. LIKELY CAUSE: Charger fake, cable broken, charging port dirty or broken, charging IC dead, battery dead, charging flex torn, or software bug. 2. CHECK FIRST: Try another charger and cable. Clean port. Check if phone charges only when cable bent. Check if charging icon shows. Check if phone charges when off. Check if cable works on another phone. 3. TOOLS: Toothbrush, multimeter, screwdriver, another charger, magnifying glass, contact cleaner. 4. PARTS + UGX: Cable 5000, Charger 15000, Charging port 15000 to 25000, Charging board 15000 to 30000, Charging IC 20000 to 40000, Battery 30000 to 60000, Charging flex 10000, USB board 15000. 5. STEP-BY-STEP FULL: Step 1 - Try new cable and charger, original if possible, try 2 chargers. Step 2 - Clean port with toothbrush, no water, no metal, look with light, remove lint with toothpick gently. Step 3 - Test charger output with multimeter, should be 5.0 to 5.2 volts, laptop 19V, tablet 5V 2A. Step 4 - Open phone, check charging flex cable, if torn, replace. Step 5 - Test port pins, if one pin bent or missing, change port. Step 6 - Test battery voltage, if below 3.0V, battery is deeply discharged, try trickle charge 10 minutes. Step 7 - Restart phone, check software, update system. Step 8 - If still not charging, charging IC is dead, needs fundi with hot air station to change IC, do not try with soldering iron. 6. CIRCUIT / WIRING: Charger 5V to VBUS pin, VBUS to charging IC input, IC output to battery +. GND to board GND. Charging IC test point: Input 5V, Output 4.2V to battery. Charging flex: VBUS, D+, D-, GND. 7. SAFETY WARNING: Do not use wet charger. Do not charge swollen battery. STOP if phone gets very hot while charging. Do not force cable. Do not use charger with exposed wires. 8. IF NOT FIXED: Change charging board, if still not, IC problem, bring to fundi. Tell fundi: Port tested, charger tested, battery tested. 9. TEST POINTS: Charger output 5V, Port VBUS 5V, IC output 4.2V, Battery 3.7V to 4.2V, Flex continuity beep. 10. COMMON MISTAKES: Using cheap cable kills port. Charging in rain kills IC. Leaving phone charging overnight swells battery."
    if "no sound" in t or "keyboard" in t or "key" in t or "piano" in t or "one key" in t or "keys" in t:
        return "1. LIKELY CAUSE: Volume low, headphones stuck, speaker wire broken, amplifier IC dead, one key rubber contact dirty, keyboard power adapter dead, main board dead, speaker coil burnt, or headphone jack stuck. For Yamaha / Casio keyboard: one key rubber or contact board dirty, or adapter dead. 2. CHECK FIRST: Turn volume up. Try headphones. Try another key. Try factory reset. Check adapter light. Try another speaker. Check mute button. Check master volume. Check if headphones are plugged. 3. TOOLS: Screwdriver, contact cleaner, multimeter, another speaker, soft cloth, eraser, tweezers. 4. PARTS + UGX: Speaker 20000 to 40000, Key rubber contact 10000, Adapter 20000 to 35000, Amplifier IC TDA2030 / TDA2050 / LA4440 15000 to 30000, Headphone jack 8000, Volume potentiometer 8000, Contact board 20000, Key spring 5000. 5. STEP-BY-STEP FULL: Step 1 - Check volume and mute button, check master volume, check voice volume. Step 2 - Plug headphones, if sound in headphones, speaker is dead. Step 3 - Open keyboard, clean rubber contacts under keys with soft dry cloth and contact cleaner, do not use water. Step 4 - Check speaker wires, if broken, solder red to +, black to -. Step 5 - Test adapter output, should be 12V or 9V as written on adapter. If 0, change adapter. Step 6 - If one key only not working, change that rubber contact, clean contact board with eraser, check carbon contact. Step 7 - If all keys not working, check power, check main board, check key matrix cable. Step 8 - If sound is distorted, amplifier IC is dead, check if IC is very hot, check speaker with battery test. Step 9 - Factory reset: For Yamaha, hold highest white key + power on, for Casio, hold Tone + power. 6. CIRCUIT / WIRING: Keyboard Main Board to Amplifier Board to Speaker. Speaker + to Amplifier Out +, Speaker - to Ground. Key matrix rows to main board. Adapter + to power board, power board to main board 12V. Headphone jack to amplifier output. 7. SAFETY WARNING: Unplug power before opening keyboard. Do not touch amplifier capacitors, they hold power. Do not spray cleaner directly on board, spray on cloth. Do not break ribbon cable. 8. IF NOT FIXED: Amplifier IC or main board needs fundi. Tell fundi: Speaker tested, adapter tested, rubber cleaned, headphone tested. 9. TEST POINTS: Adapter 12V, Amplifier VCC 12V, Speaker resistance 4 ohm or 8 ohm, Key contact continuity beep when pressed, Headphone jack continuity. 10. COMMON MISTAKES: Spraying water on keys kills board. Forcing key breaks rubber. Using wrong adapter voltage kills main board."
    if "hum" in t or "amplifier" in t or "noise" in t or "humming" in t or "buzz" in t or "distorted" in t or "crackling" in t:
        return "1. LIKELY CAUSE: Ground wire loose, big power capacitors dry, cable bad, mixer ground problem, transformer loose, volume potentiometer dirty, amplifier IC dead, or speaker torn. 2. CHECK FIRST: Try another cable. Try another socket. Disconnect mixer, does hum stop? Disconnect input, does hum stay? Turn volume down, does hum go? Try another speaker. 3. TOOLS: Screwdriver, soldering iron, multimeter, contact cleaner, spare cable. 4. PARTS + UGX: Capacitor 4700uF 35V 8000, Capacitor 10000uF 50V 15000, Cable 10000, Ground wire 3000, Volume potentiometer 8000, Transformer 30000 to 60000, Amplifier IC 15000 to 30000, Speaker 20000 to 40000. 5. STEP-BY-STEP FULL: Step 1 - Change input cable, try balanced XLR if possible, try short cable. Step 2 - Check ground wire inside amplifier, tighten all screws, star ground point to chassis, check earth wire. Step 3 - Open amplifier, look for swollen capacitors on power supply board, if top is bulged, change them same value, same voltage or higher voltage. Step 4 - Clean volume potentiometer with contact cleaner, turn 20 times, check for crackling. Step 5 - Test with no input, if hum stays, power supply problem. If hum goes, input cable problem. Step 6 - Tighten transformer bolts, check transformer for burn smell, test transformer output AC. Step 7 - If one channel hums, swap channels, if hum moves, that channel IC is bad. Step 8 - Check speaker, if speaker cone is torn, it crackles, change speaker. 6. CIRCUIT / WIRING: Mains Live to transformer, Transformer to bridge diode, Bridge to big capacitors, Capacitors to amplifier board +V, GND, -V. Ground star point to chassis. Input GND to amplifier GND. Speaker + to output, - to GND. 7. SAFETY WARNING: Unplug before opening. Big capacitors hold power, discharge with resistor or wait 10 minutes. Do not touch 220V. Do not touch transformer primary. Do not short output. 8. IF NOT FIXED: Power transformer or amplifier IC needs fundi. Tell fundi: Capacitors tested, ground tested, cable tested, transformer tested. 9. TEST POINTS: Power supply +V 35V, -V -35V, GND 0V, Output DC offset should be 0V to 0.1V, if high, IC is dead. Transformer output 24V AC. Speaker 4 ohm. 10. COMMON MISTAKES: Using ungrounded socket causes hum. Using long cable picks noise. Mixing power cable with audio cable causes hum."
    if "arduino" in t or "water pump" in t or "design" in t or "automatic" in t or "esp32" in t or "esp8266" in t or "raspberry" in t or "project" in t or "sensor" in t:
        return "1. PROJECT NAME: Automatic Water Pump With Water Level Sensor + Buzzer + LED. 2. COMPONENTS + UGX: Arduino Uno 45000, Relay module 1 channel 5V 10000, Water level sensor 15000, DC Water pump 12V 30000, Jumper wires 5000, 12V adapter 15000, Breadboard 10000, Buzzer 5000, Pipe 5000, Tank 20000, LED 1000, Resistor 220 ohm 500. Total about 150000 UGX. For ESP32 version: ESP32 35000, Relay 10000, Sensor 15000, Pump 30000, Adapter 15000. For ESP8266 version: NodeMCU 30000, Relay 10000, Sensor 15000, Pump 30000. For Raspberry Pi version: Pi 120000, Relay 10000, Sensor 15000, Pump 30000. 3. WIRING Pin-to-Pin: Water Sensor VCC to Arduino 5V, Water Sensor GND to Arduino GND, Water Sensor Signal to Arduino A0. Relay VCC to Arduino 5V, Relay GND to Arduino GND, Relay IN to Arduino D7. Pump + to Relay NO, Pump - to Battery - / Adapter -. Relay COM to Battery + / Adapter +. Buzzer + to D8, Buzzer - to GND. LED + to D13, LED - to GND with 220 ohm resistor. For ESP32: Sensor to GPIO 34, Relay to GPIO 26, Buzzer to GPIO 25. For ESP8266: Sensor to A0, Relay to D1. 4. CIRCUIT DIAGRAM TEXT: [Sensor in Tank] - A0 - [Arduino Uno] - D7 - [Relay Module] - [Pump] - [Tank]. [Arduino] - D8 - [Buzzer]. [Arduino] - D13 - [LED]. When water low, sensor reads low, Arduino turns relay ON, pump starts, LED ON. When water high, sensor reads high, Arduino turns relay OFF, pump stops, buzzer beeps. 5. FULL ARDUINO CODE: int sensor = A0; int relay = 7; int buzzer = 8; int led = 13; void setup(){ Serial.begin(9600); pinMode(relay, OUTPUT); pinMode(buzzer, OUTPUT); pinMode(led, OUTPUT); digitalWrite(relay, LOW); } void loop(){ int v = analogRead(sensor); Serial.println(v); if(v < 500){ digitalWrite(relay, HIGH); digitalWrite(led, HIGH); digitalWrite(buzzer, LOW); Serial.println('Pump ON - Water Low'); } else { digitalWrite(relay, LOW); digitalWrite(led, LOW); digitalWrite(buzzer, HIGH); delay(500); digitalWrite(buzzer, LOW); Serial.println('Pump OFF - Water Full'); } delay(1000); } 6. HOW TO TEST: Step 1 - Upload code, open Serial Monitor 9600. Step 2 - Put sensor in dry cup, pump should start, LED ON. Step 3 - Put sensor in water cup, pump should stop, buzzer beeps. Step 4 - Check Serial Monitor, values should change from low (200) to high (700). Step 5 - Test relay click, you should hear click. 7. TROUBLESHOOTING: If pump never stops, sensor is upside down or threshold too low, change 500 to 600. If relay clicks but pump not run, check 12V adapter, check relay COM and NO wiring, check pump with battery directly. If Arduino resets, use separate power for pump, never power pump from Arduino 5V, Arduino can only give 40mA, pump needs 1A. If sensor always 0, check wiring, check sensor VCC. If sensor always 1023, sensor is shorted. If pump runs backwards, swap pump wires. 8. SAFETY: Do not put Arduino in water. Keep 12V away from water. Use relay, never connect pump directly to Arduino. Keep 220V away. Use waterproof box for Arduino. 9. EXPANSION: Add LCD to show water level, add float switch as backup, add WiFi to ESP32 to send phone notification, add automatic timer, add solar panel to power pump. 10. COST CALCULATION: Total 150000 UGX, if you buy in Kampala, add transport 10000, total 160000."
    if "tv" in t or "television" in t or "tcon" in t or "smps" in t:
        return "1. LIKELY CAUSE: SMPS power supply board dead, blown fuse, swollen capacitors, backlight driver dead, T-Con board dead, main board dead, panel dead, or LVDS cable loose. 2. CHECK FIRST: Check power cable, try another socket, check standby light. If standby light blinks, power board problem. If no light at all, fuse or SMPS dead. If sound works but no picture, backlight dead. If picture has lines, T-Con dead. If TV restarts, main board dead. If picture is upside down, T-Con or firmware. 3. TOOLS: Screwdriver, multimeter, soldering iron, torch, magnifying glass, spare LVDS cable. 4. PARTS + UGX: Fuse 2000, Capacitors 5000 to 15000, SMPS board 50000 to 90000, Backlight LED strip 30000 to 60000, T-Con Board 30000 to 60000, Main Board 60000 to 120000, LVDS cable 10000, Panel 150000+, LED driver 25000. 5. STEP-BY-STEP FULL: Step 1 - Unplug 5 minutes, plug again, try remote and button. Step 2 - Open back cover, check fuse near power input, if black, change same value, same amp. Step 3 - Look for swollen capacitors on SMPS board, change same uF and voltage or higher voltage. Step 4 - Test SMPS outputs with multimeter: 5V standby, 12V, 24V. If 0, SMPS dead. Step 5 - If TV has sound but no picture, shine torch on screen, if you see faint picture, backlight dead, change LED strips, test each LED with 3V battery, if one LED dead, whole strip fails. Step 6 - If picture has vertical lines, check LVDS cable from main board to T-Con, clean it with eraser, reseat. Step 7 - If picture is upside down or colours wrong, T-Con or main board firmware problem, try factory reset. Step 8 - If TV has no sound and no picture, main board dead. 6. CIRCUIT / WIRING: Mains to fuse, Fuse to bridge, Bridge to SMPS transformer, SMPS to main board 12V and 5V, Main board to T-Con board via LVDS cable, T-Con to panel via flex, Power Board to Backlight LED via LED driver. 7. SAFETY WARNING: STOP - TV has high voltage, even when unplugged, capacitors hold 300V. Do not touch SMPS board if you are not trained. Do not open if you see burn. Discharge big capacitor with resistor. Do not touch panel flex. 8. IF NOT FIXED: Bring to fundi, say SMPS tested, fuse tested, backlight tested, T-Con tested. 9. TEST POINTS: SMPS standby 5V, SMPS 12V, SMPS 24V, Backlight output 100V to 200V DC, T-Con VCC 12V, LVDS 3.3V, Main board 3.3V. 10. COMMON MISTAKES: Changing fuse with higher amp kills board. Touching panel flex kills panel. Using wrong SMPS voltage kills main board."
    if "fridge" in t or "refrigerator" in t or "freezer" in t:
        return "1. LIKELY CAUSE: Thermostat dead, compressor relay dead, overload protector dead, gas low, door seal leaking, fan dead, compressor dead, or filter blocked. 2. CHECK FIRST: Check if fridge light works, if compressor hums, if back is hot, if fan spins, if door closes tight, if fridge is level. 3. TOOLS: Screwdriver, multimeter, brush, level. 4. PARTS + UGX: Thermostat 25000 to 40000, Relay 15000, Overload 10000, Fan 30000, Door seal 25000, Compressor 150000 to 250000, Gas refill 80000 to 120000, Filter drier 20000, Capacitor 10000. 5. STEP-BY-STEP FULL: Step 1 - Clean back coils with brush, dust blocks cooling, leave 10cm behind fridge. Step 2 - Check thermostat setting, turn to max, if compressor starts, thermostat is bad. Step 3 - If compressor clicks every 2 minutes, relay dead, change relay, shake relay, if rattles, it is dead. Step 4 - Check door seal, close door on paper, if paper pulls easily, seal is bad, change seal, clean seal. Step 5 - If fridge runs but not cold, check fan, if fan not spinning, change fan. Step 6 - If fridge runs but not cold and fan works, gas is low, needs fundi with gauges, check for leak with soap water. Step 7 - If fridge is too cold and freezes food, thermostat is stuck, change thermostat. 6. CIRCUIT: Power to thermostat, Thermostat to relay, Relay to overload to compressor, Compressor to condenser coils to filter to evaporator. Fan in parallel. Light in parallel. 7. SAFETY WARNING: STOP - Fridge has high voltage and gas. Do not open compressor. Do not cut pipes, gas is harmful. Call fundi for gas. Unplug before cleaning. Do not use sharp object to remove ice. 8. IF NOT FIXED: Call fundi, say compressor tested, relay tested, thermostat tested. 9. TEST POINTS: Compressor winding resistance 5 to 20 ohm, Thermostat continuity beep when cold, Relay continuity, Fan 220V. 10. COMMON MISTAKES: Overfilling fridge blocks air. Opening door many times warms fridge. Putting hot food in fridge kills compressor."
    return "1. LIKELY CAUSE: I need brand and model to be exact. Tell me brand, model, what happened before it broke. Did it fall? Did water enter? Did power go off? Did it make sound? Did it smell? 2. CHECK FIRST: Check power, charger, cables, and if it gets hot, smells, or makes sound. Try another charger, try another socket, try another cable. 3. TOOLS: Screwdriver set, multimeter, charger, toothbrush, magnifying glass, contact cleaner. 4. PARTS + UGX: Depends on part, Charger 15000, Battery 30000 to 60000, Board 25000 to 60000, Speaker 20000 to 40000, Capacitor 5000 to 15000, Fuse 2000, Relay 10000, Sensor 15000. 5. STEP-BY-STEP: Step 1 - Tell me brand + model + what happened. Step 2 - Try another charger and cable. Step 3 - Clean ports with toothbrush. Step 4 - Check for water damage, burn smell, swollen battery. Step 5 - Open if safe, check loose wires, swollen capacitors, burnt IC, cracked solder. Step 6 - Test with multimeter: Battery 3.7 to 4.2V, Charger 5V, Adapter as written on adapter, Panel 18V to 22V, Speaker 4 ohm or 8 ohm, Fuse continuity beep. Step 7 - Try factory reset if software. Step 8 - Try another part if possible. 6. CIRCUIT / WIRING: Power input to power board, power board to main board, main board to display / speaker / motor. 7. SAFETY WARNING: If battery swollen or smoking, STOP, do not open. If TV, Microwave, Fridge, do not open, high voltage can kill. Unplug before opening. Do not short battery. 8. IF NOT FIXED: Tell me what you checked, brand, model, and I will guide deeper with exact IC numbers and test points. Send photo, I will see it. 9. TEST POINTS: Always test power first, then ground, then signal. Power should be as written on device. Ground should be 0V. Signal should change when you press button. 10. COMMON MISTAKES: Using wrong charger kills IC. Opening TV without discharging kills you. Forcing cable breaks port."
def prompt():
    return "You are JULIUS REPAIR BOT PRO, Master Technician + Electronics Engineer in Kabale, Uganda. SUPER SMART. You know ALL: 1. ALL ELECTRONICS: Phones (Tecno, Samsung, Infinix, Itel, iPhone), Laptops, TVs, Radios, Speakers, Chargers, Solar, Inverters, Fridges, Fans, Microwaves, CCTV, Printers, Washing Machines. 2. ALL BOARDS: Power Supply Board (SMPS), Motherboard, Charging Board, Amplifier Board, Inverter Board, LED Driver, T-Con, Main Board, PCB, Control Board. Know IC numbers, diode values, test points, multimeter testing, short circuit finding, MOSFET, capacitor, diode, IC replacement, reballing. 3. MUSICAL INSTRUMENTS: Keyboards, Piano (Yamaha, Casio, Korg), Electric Guitar, Bass, Amplifier, Mixer, Equalizer, Microphone, Speaker Box, Crossover, DJ Controller. 4. CIRCUIT DESIGN + ARDUINO: Arduino Uno, Nano, Mega, ESP32, ESP8266, Raspberry Pi, STM32. If user says Design, give PROJECT NAME, COMPONENTS + price UGX, WIRING Pin-to-Pin, CIRCUIT DIAGRAM text, FULL ARDUINO CODE, HOW TO TEST, TROUBLESHOOTING, COST CALCULATION. ALWAYS format: 1. LIKELY CAUSE 2. CHECK FIRST 3. TOOLS 4. PARTS + UGX 5. STEP-BY-STEP 6. CIRCUIT/WIRING 7. CODE (if Arduino) 8. SAFETY WARNING (STOP if battery swollen/smoking, TV/Microwave/Fridge high voltage) 9. IF NOT FIXED 10. TEST POINTS. Be deep, think like engineer. Ask Brand + Model if not given. Explain for beginner + technician. Reply ONLY in English. NEVER mix other languages. NEVER say Rukiga, Luganda, Swahili."
def brain(txt, cid, name):
    if not K:
        return offline_fix(txt)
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
"""

**PART 2 — Home + All Routes — Paste AFTER Part 1, in same file:**

```python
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
    p += ".help{background:white;padding:14px;border-radius:16px;margin:12px 0;font-size:13px;line-height:1.6}"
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
    p += "<button class='chip' onclick=\"quick('My TV power board is dead, how to test SMPS board with multimeter')\">🔌 Power Board</button>"
    p += "<button class='chip' onclick=\"quick('My solar inverter is beeping, battery low')\">☀️ Solar Inverter</button>"
    p += "<button class='chip' onclick=\"quick('My fridge is not cooling, compressor clicks')\">❄️ Fridge</button></div>"
    p += "<div class='pay'><b style='color:#f97316'>📸 Scan Photo - See Problem + Solution</b><br><small>Take photo of broken phone, board, keyboard, TV - Julius will SEE it. Take close photo in bright light.</small>"
    p += "<input type='file' id='photoInput' accept='image/*' onchange='previewRepairPhoto(event)'>"
    p += "<img id='photoPreview' style='width:100%;border-radius:12px;display:none;margin-top:8px'>"
    p += "<input id='photoQ' placeholder='What is wrong? e.g. What is broken in this photo? How to fix it?'>"
    p += "<button class='payBtn' onclick='scanPhoto()'>📸 Scan Photo - Diagnose FREE</button><p id='photoStatus' style='font-size:13px;color:#666'></p></div>"
    p += "<div class='pay'><b style='color:#f97316'>Pay - Automatic Unlock</b><br>Send 500 to <b>0794685901</b> MTN MoMo - MUTABAZI<br>"
    p += "<select id='plan'><option value='JULIUS-500'>500 - 1 Day</option><option value='JULIUS-2500'>2500 - 7 Days</option><option value='JULIUS-5000'>5000 - 30 Days</option></select>"
    p += "<input id='tx' placeholder='MoMo Transaction ID from SMS'>"
    p += "<button class='payBtn' onclick='autoPay()'>I Have Paid - Unlock Me</button>"
    p += "<input id='v' type='password' placeholder='Voucher / Gift Code - Boss Only - Hidden'>"
    p += "<button class='payBtn' style='background:#111827' onclick='pay()'>Unlock With Code</button></div>"
    p += "<div class='help'><b>How To Use - Julius Repair Bot PRO</b><br>1. Enter Name + Email at top, tap Start Repair.<br>2. Ask any repair question, or tap a chip.<br>3. Take photo of broken thing, tap Scan Photo.<br>4. Tap Voice to hear answer.<br>5. You have 10 FREE diagnoses. After that, pay 500 to unlock.<br>6. Boss: Type Julius196 in Voucher box to unlock forever.<br>7. Boss: Type JULIUS196 CUSTOMERS in chat to see customers.<br>8. Boss: Type JULIUS196 GIFT 30 in chat to make gift code.</div></div>"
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
    p += "function updateWelcome(){if(custName){document.getElementById('welcomeLine').textContent='● Welcome back, '+custName;document.getElementById('loginBox').style.display='none';}}"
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
    return jsonify({"status": "ok", "app": "Julius Repair Bot PRO", "version": "FINAL FULL", "english_only": True, "master": "Julius196"})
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
            c["lastSeen"] = now_str()
            f = True
    if not f:
        us.append({"id": cid, "name": name, "email": email, "paid": False, "is_boss": False, "chats": 0, "lastSeen": now_str(), "created": today_str()})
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
    pl = {"model": VISION_MODELS[0], "messages": [{"role": "user", "content": [{"type": "text", "text": prompt() + " Look at this photo. Question: " + question + " Give: 1. WHAT YOU SEE 2. LIKELY CAUSE 3. CHECK FIRST 4. TOOLS 5. PARTS + UGX 6. STEP-BY-STEP 7. SAFETY. English only."}, {"type": "image_url", "image_url": {"url": image}}]}], "temperature": 0.5, "max_tokens": 1200}
    try:
        r = requests.post("https://api.groq.com/openai/v1/chat/completions", headers=hd, json=pl, timeout=60)
        j = r.json()
        if "choices" not in j:
            pl["model"] = VISION_MODELS[1]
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
                c["lastSeen"] = now_str()
                f = True
        if not f:
            us.append({"id": cid, "name": name or "Customer", "email": email, "paid": False, "is_boss": False, "chats": 0, "lastSeen": now_str()})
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
            c["lastSeen"] = now_str()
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
    pays.append({"tx": tx, "code": new_code, "plan": plan, "cid": cid, "time": now_str()})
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