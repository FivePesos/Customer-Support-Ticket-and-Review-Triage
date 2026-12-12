# Customer Support Ticket & Review Triage System

An asynchronous backend AI service built with **FastAPI**, **MySQL 8**, and **PyTorch / ONNX Runtime** that ingests customer support tickets and reviews, classifies them by department and urgency using a fine-tuned Transformer model, and stores predictions alongside a human-in-the-loop feedback audit trail.

---

## Architecture & Input–Process–Output (IPO)

```text
[Client / Webhook]
       │  POST /tickets (subject, body, customer_email)
       ▼
[FastAPI Application] ──► [MySQL 8] (tickets, predictions, human_feedback)
       │
       ▼
[ONNX Runtime Engine] ──► Fine-tuned DistilBERT (CPU Inference)
```

| Stage       | Component                | Description                                                                                                                                              |
| :---------- | :----------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Input**   | `POST /tickets`          | Receives `customer_email`, `subject`, and unstructured `body` text validated via Pydantic schemas.                                                       |
| **Process** | Validation & Persistence | Stores the incoming ticket in MySQL (`status = OPEN`) via async SQLAlchemy 2.0.                                                                          |
|             | Tokenization & Inference | Tokenizes `subject + body` and runs CPU inference through an exported `.onnx` Transformer model.                                                         |
|             | Routing & Audit Logging  | Records predicted category, urgency (`LOW`–`CRITICAL`), confidence score, and latency in `predictions`, flagging low-confidence items for manual review. |
| **Output**  | Triage Response & Queues | Returns structured JSON classification results and powers filtered queue queries (`GET /tickets?urgency=CRITICAL&status=TRIAGED`).                       |

---

## Tech Stack

- **Backend Framework:** Python 3.12, FastAPI, Pydantic v2, Uvicorn
- **Database & ORM:** MySQL 8, SQLAlchemy 2.0 (Async), `asyncmy`, Alembic
- **Machine Learning:** PyTorch, Hugging Face Transformers (`DistilBERT`), ONNX Runtime
- **Infrastructure & Testing:** Docker, Docker Compose, Pytest, `httpx`

---

## Project Structure

```text
├── app/
│   ├── api/            # Versioned REST endpoints (/tickets, /health)
│   ├── core/           # Configuration, settings, and ONNX lifespan loader
│   ├── models/         # Async SQLAlchemy ORM models
│   ├── schemas/        # Pydantic request/response contracts
│   ├── services/       # ONNX inference engine & triage business logic
│   └── main.py         # FastAPI application entry point
├── ml/
│   ├── scripts/        # PyTorch fine-tuning & ONNX export/parity scripts
│   └── artifacts/      # Exported .onnx models & tokenizers (gitignored)
├── tests/              # API & ONNX numerical parity tests
├── docker-compose.yml  # FastAPI + MySQL 8 multi-container setup
├── Dockerfile          # Multi-stage lightweight runtime image
├── requirements.txt    # Python runtime dependencies
└── .env.example        # Environment variable template
```

---

## Local Setup

### 1. Clone & Configure Environment

```bash
git clone [https://github.com/](https://github.com/)<your-username>/ticket-triage-system.git
cd ticket-triage-system
copy .env.example .env
```

### 2. Run with Docker Compose (Recommended)

```bash
docker compose up --build
```

Once running, access the interactive OpenAPI documentation at `http://localhost:8000/docs`.

### 3. Local Virtual Environment (Optional)

```bash
python -m venv env
env\Scripts\activate

pip install -r requirements.txt
uvicorn app.main:app --reload
```

---

## Roadmap

- [x] **Milestone 1:** Repository structure, Docker Compose skeleton, and FastAPI + MySQL schema setup
- [ ] **Milestone 2:** Fine-tune DistilBERT on support/review dataset and export to ONNX
- [ ] **Milestone 3:** Wire ONNX inference service to FastAPI and MySQL `predictions` table
- [ ] **Milestone 4:** Add `POST /tickets/{id}/feedback` endpoint and integration test suite
