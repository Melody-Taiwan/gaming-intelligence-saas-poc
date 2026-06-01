# Gaming Intelligence SaaS - Core API Platform (PoC)

A high-performance, production-ready Proof of Concept (PoC) built with **FastAPI** for tracking global mobile gaming Live-ops, content drops, and secure media asset delivery.

## 🚀 Key Architectural Features

- **Automated Ingestion Pipeline:** Simulates parsing raw game event drops from CSV files into memory structures on service startup.
- **Dynamic Tier Enforcement:** Implements middleware-level parameter interception to enforce data visibility and limits based on user subscription tiers (`free`, `standard`, `enterprise`).
- **Secure Asset Delivery Strategy:** Modeled to support Cloudflare R2 / AWS S3 presigned short-lived URLs, optimizing bandwidth costs (eliminating Egress fees via R2 architecture) while securing intellectual property.
- **Asynchronous Foundation:** Leveraging FastAPI's async/await infrastructure to handle high-concurrency read requests from enterprise dashboard clients.

## 🛠️ Tech Stack Preferred

- **Framework:** FastAPI (Python)
- **Server:** Uvicorn (ASGI)
- **Target Storage (Production):** PostgreSQL (Structured Data) & Cloudflare R2 (Object Storage)

## 📦 Local Setup & Installation

1. Clone the repository:
   ```bash
   git clone <your-github-repo-url>
   cd gaming_saas_demo

```

2. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate

```


3. Install dependencies:
```bash
pip install -r requirements.txt

```


4. Run the development server:
```bash
uvicorn main:app --reload

```



## 🌐 Interactive API Documentation

Once the server is running locally, navigate to:

* **Swagger UI:** `http://127.0.0.1:8000/docs` - To test live-ops data filtering and tier restrictions interactively.
* **ReDoc:** `http://127.0.0.1:8000/redoc` - Alternative clean documentation view.
