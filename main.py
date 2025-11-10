import os, json, time, requests
from datetime import datetime
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
url = "https://sandbox.mkonnekt.net/ch-portal/api/v1/orders/recent"
key = os.getenv("OPENAI_API_KEY")
mdl = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

cache_data = None
cache_time = 0

def get_data():
    global cache_data, cache_time
    if cache_data and (time.time() - cache_time < 300):
        return cache_data
    
    print("fetching data...")
    try:
        r = requests.get(url, timeout=10)
        if r.status_code != 200: return []
        d = r.json()
        orders = []
        if isinstance(d, list): orders = d
        elif isinstance(d, dict):
             for k,v in d.items():
                 if isinstance(v, list):
                     orders = v
                     break
        cache_data = orders
        cache_time = time.time()
        return orders
    except:
        print("error in getting data")
        return []

def simplify(raw):
    out = []
    for o in raw:
        if 'total' not in o or 'createdTime' not in o: continue
        items = []
        if 'lineItems' in o and o['lineItems']:
            for i in o['lineItems']:
                items.append({'n': i.get('name','?'), 'p': (i.get('price',0) or 0)/100})
        out.append({'dt': o.get('createdTime'), 'st': o.get('state'), 
                   'tot': o.get('total',0)/100, 'items': items})
    return json.dumps(out)

def ask_bot(q, ctx):
    if not key: return "no api key"
    cli = OpenAI(base_url="https://api.groq.com/openai/v1", api_key=key)
    sys = f"Role: Sales Insight Agent. Time: {datetime.now()}. Answer using JSON data provided. 'tot'=USD, 'locked'=completed sale."
    try:
        res = cli.chat.completions.create(model=mdl, temperature=0.2,
            messages=[{"role":"system","content":sys + "\nData:\n"+ctx}, {"role":"user","content":q}])
        return res.choices[0].message.content
    except Exception as e: return str(e)


print("Sales Agent. Type 'exit' to stop.")
d = get_data()
if not d:
    print("Errorno data found")
    exit()
ctx = simplify(d)

while True:
    try:
        usr = input("\nCustomer: ")
        if usr.lower() in ['exit','quit','stop','e']: break
        if not usr.strip(): continue
        
        new_d = get_data()
        if new_d != d:
            d = new_d
            ctx = simplify(d)
            
        ans = ask_bot(usr, ctx)
        print("Agent:\n" + ans)
    except KeyboardInterrupt:
        break