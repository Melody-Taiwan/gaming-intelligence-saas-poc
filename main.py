import csv
from io import StringIO
from fastapi import FastAPI, HTTPException, Query
from typing import Optional, List, Dict, Any

app = FastAPI(
    title="Gaming Intelligence SaaS Core API",
    description="Production-ready PoC for tracking global mobile gaming Live-ops, events, and asset delivery.",
    version="1.0.0"
)

# 1. Mock Database (Simulating data ingested from a third-party CSV)
# In production, this will be replaced by PostgreSQL
LIVEOPS_DATABASE: List[Dict[str, Any]] = []

# 2. Mock CSV Data (Simulating the client's raw event drops)
MOCK_CSV_DATA = """game_id,game_name,event_type,title,start_date,media_key
101,Genshin Impact,gacha,Version 4.6 Character Banner,2026-05-01,assets/genshin_v46.mp4
101,Genshin Impact,battle_pass,Gnostic Hymn Season 22,2026-05-05,assets/genshin_bp.png
102,PUBG Mobile,collab,Neon Genesis Evangelion Crossover,2026-05-10,assets/pubg_eva.mp4
103,Monopoly GO,tournament,Boardwalk Blitz Extravaganza,2026-05-12,assets/mogo_blitz.png
"""

# 3. Simulated Ingestion Service (Runs automatically on startup)
@app.on_event("startup")
def ingest_initial_csv_data():
    """Simulates parsing raw CSV files and storing them into the database."""
    global LIVEOPS_DATABASE
    f = StringIO(MOCK_CSV_DATA.strip())
    reader = csv.DictReader(f)
    for row in reader:
        LIVEOPS_DATABASE.append({
            "game_id": row["game_id"],
            "game_name": row["game_name"],
            "event_type": row["event_type"],
            "title": row["title"],
            "start_date": row["start_date"],
            # Raw object storage key, later used for generating Cloudflare R2 Signed URLs
            "raw_media_key": row["media_key"] 
        })
    print(f"[SUCCESS] Ingested {len(LIVEOPS_DATABASE)} Live-ops records from raw CSV.")


# 4. API Endpoints
@app.get("/")
def read_root():
    return {
        "status": "online",
        "service": "Gaming Intelligence Backend",
        "documentation": "/docs"
    }

@app.get("/api/v1/releases", response_model=List[Dict[str, Any]])
def get_liveops_releases(
    game_id: Optional[str] = Query(None, description="Filter by unique Game ID"),
    tier: str = Query("free", description="Subscription level: 'free', 'standard', or 'enterprise'")
):
    """
    Fetch mobile game Live-ops releases with dynamic Tier Enforcement & Asset Signing simulation.
    """
    # Filter by Game ID if provided
    results = LIVEOPS_DATABASE
    if game_id:
        results = [record for record in results if record["game_id"] == game_id]
        
    if not results:
        raise HTTPException(status_code=404, detail="No Live-ops records found for the given criteria.")

    processed_response = []
    for record in results:
        # Create a shallow copy to avoid mutating our core "database"
        output = record.copy()
        
        # --- Tier Enforcement Logic ---
        if tier.lower() == "free":
            # Free tier doesn't get high-bandwidth video assets
            if output["raw_media_key"].endswith((".mp4", ".mov")):
                output["secure_media_url"] = "Upgrade to Tier [Standard/Enterprise] to unlock video previews."
            else:
                output["secure_media_url"] = f"https://mock-r2-cdn.com/{output['raw_media_key']}?token=expired_soon_free_token"
                
        elif tier.lower() in ["standard", "enterprise"]:
            # Premium tiers get fully signed, un-throttled Cloudflare R2 Presigned URLs
            output["secure_media_url"] = f"https://r2.gaming-saas.io/{output['raw_media_key']}?X-Amz-Algorithm=AWS4-HMAC-SHA256&Expires=900"
            output["premium_access"] = True
            
        processed_response.append(output)

    return processed_response