# BolOps — Multilingual Voice-to-Action Agent for Indian SMBs

**Build with Google Gemini 2026 (PS 02: Voice-Driven Agentic Workflow Automation)**  
Built by **Shivam Rai** (Surat, Gujarat, India)

- **Live Working Prototype:** https://bolops-agent.netlify.app/
- **68-Second Demo Video:** https://youtu.be/KlRwtGQl3hA
- **Build Journey (LinkedIn):** https://lnkd.in/p/gbeAd67G

---

## The Problem
Over 60 million Indian micro-enterprises (travel desks, local repair counters, kirana and service shops) juggle walk-in customers in noisy 70+ dB environments while manually writing paper khata ledgers, booking logs, and WhatsApp confirmations. Typing into complex dashboards is too slow, and operators naturally speak code-mixed **Hindi, Hinglish, and Gujarati**.

## Architecture: Gemini Live Native Audio + Google ADK
1. **Multilingual Native-Audio Ingress (`gemini-live-2.5-flash-native-audio`)**
   - Streams 16 kHz PCM audio bidirectionally with native Voice Activity Detection (VAD).
   - Supports **sub-180 ms mid-speech barge-in** in Gujarati and Hindi on noisy 72 dB shop floors, cancelling prior TTS immediately and re-parsing corrections.
2. **Deterministic Tool Orchestration (`google.adk.Agent`)**
   - Executes structured JSON-schema tools in `agent.py`:
     - `book_service(customer, service_route, schedule)`
     - `update_khata(customer, amount_inr, note, operator_approved)`
     - `issue_receipt(customer, service_route, amount_inr, booking_id)`
   - **Human-in-the-Loop (HITL) Guardrail:** Automatically pauses financial entries `>= ₹2,000` for explicit 1-tap operator confirmation before committing to the ledger.
3. **Live Web Console (`index.html`)**
   - Connects directly to **Gemini 2.5 Flash Function Calling** (`execute_bolops_workflow`) via a user-supplied free Google AI Studio API key (with built-in local fallback for instant offline evaluation).
   - Includes Live Bookings, Khata Ledger, 1-Tap WhatsApp Digital Receipts, and an interactive **Unit Economics & ADK** calculator.

## SMB Unit Economics (Serverless Pay-Per-Use)
| Metric | Value (40 Daily Ops / Shop, 12s Avg Turn) |
|---|---|
| Cost per Voice Operation | **₹0.04** (4 paise) |
| Monthly Cloud Cost per Shop | **₹48 / month** |
| Staff Time Saved per Shop | **~100 hours / month** |

## Repository Structure
- `index.html` — Live single-file BolOps web prototype (Gemini 2.5 Flash function calling, Web Speech API live barge-in, ADK trace, Khata, Receipts, Unit Economics).
- `agent.py` — Google ADK Python reference agent (`google.adk.agents.Agent`) defining `book_service`, `update_khata`, and `issue_receipt` with the ₹2,000 HITL guardrail.
- `requirements.txt` — Python dependencies (`google-adk`, `google-genai`).

## Quick Start
1. Open the live hosted app at **https://bolops-agent.netlify.app/** (or open `index.html` locally).
2. Click **Connect Free Gemini Key** to add a free Google AI Studio API key (or run immediately with the built-in demo presets & Barge-In test).
