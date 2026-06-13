from fastapi import FastAPI, Query, Request
from fastapi.responses import HTMLResponse
import base64
import random
import hashlib

app = FastAPI(title="Project OMEGA - Ultimate Scraping Sandbox")

# ==========================================
# 🧠 DYNAMIC DATA GENERATOR (50 ITEMS)
# ==========================================
ADJECTIVES = ["Quantum", "Stealth", "Neuro", "Cyber", "Void", "Ghost", "Neon", "Shadow", "Plasma", "Dark", "Zero-Day", "Apex"]
NOUNS = ["Protocol", "Exploit", "Proxy", "Core", "Node", "Drive", "Implant", "Deck", "Key", "Virus", "Rootkit", "Firewall"]

MOCK_PRODUCTS = []
random.seed(42)  # Seed fixed rakha hai taaki data har baar same rahe

for i in range(1, 51):
    name = f"{random.choice(ADJECTIVES)} {random.choice(NOUNS)} v{random.randint(1,9)}.{random.randint(0,9)}"
    price = round(random.uniform(50, 9000), 2)
    secret_hash = hashlib.md5(f"secret_{i}".encode()).hexdigest()[:10]
    
    MOCK_PRODUCTS.append({
        "id": f"SYS-{i:03d}",
        "title": name,
        "price": price,
        "rating": round(random.uniform(3.0, 5.0), 1),
        "stock": random.choice([0, random.randint(1, 50)]),
        "hash": secret_hash
    })

ITEMS_PER_PAGE = 5
TOTAL_PAGES = 10

# ==========================================
# 🌐 ROUTE & RENDERER
# ==========================================
@app.get("/", response_class=HTMLResponse)
async def home(request: Request, page: int = Query(1, alias="page")):
    # Pagination
    if page < 1: page = 1
    if page > TOTAL_PAGES: page = TOTAL_PAGES
    
    start_idx = (page - 1) * ITEMS_PER_PAGE
    end_idx = start_idx + ITEMS_PER_PAGE
    paginated_products = MOCK_PRODUCTS[start_idx:end_idx]

    # HTML Generator
    product_cards_html = ""
    
    # 🪤 HONEYPOT TRAP (Fake item invisible to humans, catches dumb scrapers)
    product_cards_html += f"""
    <div class="cyber-card honeypot" style="display:none; opacity:0; position:absolute; left:-9999px;">
        <h2 class="item-title">HONEYPOT DETECTOR - DO NOT SCRAPE</h2>
        <span class="price-val">999999.99</span>
        <a href="/ban-ip">Click Here</a>
    </div>
    """

    for prod in paginated_products:
        status_text = "ONLINE" if prod["stock"] > 0 else "OFFLINE"
        status_color = "#00ffcc" if prod["stock"] > 0 else "#ff003c"
        
        # 🧩 PRICE FRAGMENTATION TRAP (Splitting price into multiple spans to confuse basic scrapers)
        price_str = str(prod["price"])
        price_html = "".join([f'<span class="digit-chunk">{char}</span>' for char in price_str])
        
        # 🔒 BASE64 ID TRAP
        encoded_id = base64.b64encode(prod["id"].encode()).decode()

        product_cards_html += f"""
        <div class="cyber-card" data-secure-hash="{prod["hash"]}">
            <div class="card-header">
                <div class="glitch-text" data-text="{prod["title"]}">{prod["title"]}</div>
            </div>
            
            <div class="meta-grid">
                <div class="meta-box">
                    <div class="meta-label">SYS_ID (B64)</div>
                    <div class="meta-value secret-id" data-b64="{encoded_id}">{'*' * 8}</div>
                </div>
                <div class="meta-box">
                    <div class="meta-label">RATING</div>
                    <div class="fake-rating" style="display:none;">5.0</div> 
                    <div class="meta-value real-rating" data-val="{prod["rating"]}">{prod["rating"]} / 5.0</div>
                </div>
                <div class="meta-box">
                    <div class="meta-label">NETWORK STATUS</div>
                    <div class="meta-value status-blink" style="color: {status_color};">{status_text}</div>
                </div>
            </div>

            <div class="price-zone">
                <span class="currency">¤</span>
                <div class="fragmented-price">
                    {price_html}
                </div>
            </div>
            
            <button class="action-btn">
                <span class="btn-text">EXTRACT DATA</span>
                <div class="scanner-line"></div>
            </button>
        </div>
        """

    # Pagination Builder
    pagination_html = ""
    for p in range(1, TOTAL_PAGES + 1):
        active = "active-node" if p == page else ""
        pagination_html += f'<a href="/?page={p}" class="page-node {active}">[{p:02d}]</a>'

    # The Final Megastructure
    return f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>OMEGA NEXUS | Level 10 Clearance</title>
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@500;700&display=swap');
            
            :root {{
                --bg: #030305;
                --primary: #00ffcc;
                --danger: #ff0055;
                --dark: #0a0e17;
                --grid: rgba(0, 255, 204, 0.05);
            }}

            * {{ box-sizing: border-box; margin: 0; padding: 0; user-select: none; }}
            
            body {{
                font-family: 'Rajdhani', sans-serif;
                background-color: var(--bg);
                color: #fff;
                min-height: 100vh;
                background-image: 
                    linear-gradient(var(--grid) 1px, transparent 1px),
                    linear-gradient(90deg, var(--grid) 1px, transparent 1px);
                background-size: 40px 40px;
                background-position: center center;
                padding: 40px 20px;
                position: relative;
                overflow-x: hidden;
            }}

            /* Matrix Scanline Overlay */
            body::after {{
                content: " ";
                display: block;
                position: fixed;
                top: 0; left: 0; bottom: 0; right: 0;
                background: linear-gradient(rgba(18, 16, 16, 0) 50%, rgba(0, 0, 0, 0.25) 50%), linear-gradient(90deg, rgba(255, 0, 0, 0.06), rgba(0, 255, 0, 0.02), rgba(0, 0, 255, 0.06));
                z-index: 999;
                background-size: 100% 2px, 3px 100%;
                pointer-events: none;
            }}

            header {{ text-align: center; margin-bottom: 50px; position: relative; }}
            .sys-warning {{ font-family: 'Orbitron', sans-serif; color: var(--danger); font-size: 0.9rem; letter-spacing: 5px; animation: blink 2s infinite; }}
            @keyframes blink {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} }}
            
            h1 {{ font-family: 'Orbitron', sans-serif; font-size: 4rem; text-transform: uppercase; letter-spacing: 10px; color: transparent; -webkit-text-stroke: 2px var(--primary); text-shadow: 0 0 20px rgba(0,255,204,0.3); margin: 10px 0; }}
            
            .container {{ max-width: 1400px; margin: 0 auto; }}
            
            .grid-container {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
                gap: 40px;
            }}

            .cyber-card {{
                background: linear-gradient(135deg, rgba(10,14,23,0.9) 0%, rgba(5,7,10,0.9) 100%);
                border: 1px solid #1f2d3d;
                padding: 30px;
                position: relative;
                clip-path: polygon(0 0, 100% 0, 100% calc(100% - 20px), calc(100% - 20px) 100%, 0 100%);
                transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
            }}

            .cyber-card::before {{
                content: ''; position: absolute; top: 0; left: 0; width: 30px; height: 30px;
                border-top: 2px solid var(--primary); border-left: 2px solid var(--primary);
            }}

            .cyber-card:hover {{ transform: translateY(-10px) scale(1.02); border-color: var(--primary); box-shadow: 0 15px 30px rgba(0,255,204,0.1); z-index: 10; }}

            .glitch-text {{ font-family: 'Orbitron', sans-serif; font-size: 1.5rem; font-weight: 700; color: #fff; margin-bottom: 25px; min-height: 60px; position: relative; }}
            
            .meta-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 15px; margin-bottom: 30px; border-top: 1px solid #1f2d3d; border-bottom: 1px solid #1f2d3d; padding: 15px 0; }}
            .meta-box {{ background: rgba(0,0,0,0.5); padding: 10px; border-left: 2px solid #334155; }}
            .meta-label {{ font-size: 0.7rem; color: #64748b; letter-spacing: 1px; margin-bottom: 5px; }}
            .meta-value {{ font-family: 'Orbitron', sans-serif; font-size: 1rem; color: #e2e8f0; }}
            
            .price-zone {{ display: flex; align-items: flex-start; justify-content: flex-end; margin-bottom: 20px; }}
            .currency {{ color: var(--danger); font-size: 1.5rem; margin-right: 10px; font-weight: bold; margin-top: 5px;}}
            .fragmented-price {{ display: flex; font-family: 'Orbitron', sans-serif; font-size: 3rem; font-weight: 900; color: var(--primary); text-shadow: 0 0 15px rgba(0,255,204,0.5); }}
            
            /* Scraping Challenge: Fragments visually stick together but HTML is broken */
            .digit-chunk {{ display: inline-block; }}

            .action-btn {{ 
                width: 100%; background: transparent; border: 1px solid var(--primary); 
                color: var(--primary); padding: 15px; font-family: 'Orbitron', sans-serif; 
                font-size: 1.1rem; font-weight: bold; letter-spacing: 3px; 
                cursor: pointer; position: relative; overflow: hidden; transition: 0.3s;
            }}
            .action-btn:hover {{ background: rgba(0,255,204,0.1); text-shadow: 0 0 5px var(--primary); }}
            
            .scanner-line {{ position: absolute; top: 0; left: -100%; width: 100%; height: 2px; background: var(--primary); box-shadow: 0 0 10px var(--primary); transition: 0s; }}
            .action-btn:hover .scanner-line {{ animation: scan 1.5s linear infinite; }}
            @keyframes scan {{ 0% {{ left: -100%; }} 100% {{ left: 100%; }} }}

            .pagination-container {{ text-align: center; margin-top: 60px; padding: 20px; background: rgba(0,0,0,0.8); border: 1px solid #1f2d3d; display: inline-block; left: 50%; position: relative; transform: translateX(-50%); clip-path: polygon(20px 0, 100% 0, 100% calc(100% - 20px), calc(100% - 20px) 100%, 0 100%, 0 20px); }}
            .page-node {{ font-family: 'Orbitron', sans-serif; display: inline-block; padding: 10px 15px; color: #64748b; text-decoration: none; font-size: 1.2rem; transition: 0.3s; margin: 0 5px; }}
            .page-node:hover {{ color: #fff; text-shadow: 0 0 8px #fff; }}
            .active-node {{ color: var(--primary); font-weight: 900; text-shadow: 0 0 10px var(--primary); border-bottom: 2px solid var(--primary); }}

        </style>
    </head>
    <body>

        <header>
            <div class="sys-warning">WARNING: UNREGISTERED CONNECTION DETECTED</div>
            <h1>OMEGA NEXUS</h1>
            <div style="font-size: 1.2rem; color: #94a3b8; font-weight: bold; letter-spacing: 2px;">DEEP WEB DATABANK // PAGE {page} OF {TOTAL_PAGES}</div>
        </header>

        <div class="container">
            <div class="grid-container">
                {product_cards_html}
            </div>

            <div class="pagination-container">
                {pagination_html}
            </div>
        </div>

    </body>
    </html>
    """