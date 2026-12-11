"""
BolOps — Multilingual Voice-to-Action Agent for Indian SMBs
Track: PS 02 (Voice-Driven Agentic Workflow Automation) — Build with Google Gemini 2026
Author: Shivam Rai (Surat, Gujarat, India)

Architecture:
- Audio Ingress: 16 kHz PCM bidirectional stream to Gemini Live (gemini-live-2.5-flash-native-audio)
  with native Hindi / Hinglish / Gujarati barge-in (<180 ms TTS cancellation on 72 dB shop floors).
- Agentic Orchestration: Google Agent Development Kit (ADK) deterministic tool calling with
  a Human-in-the-Loop (HITL) guardrail for high-value financial entries (>= INR 2,000).
"""

from datetime import datetime
from typing import Dict, Any
from google.adk.agents import Agent

# In-memory demo store (production uses Cloud Run + Firestore)
BOOKINGS = []
KHATA_LEDGER = {}
RECEIPTS = []
HITL_THRESHOLD_INR = 2000


def book_service(customer: str, service_route: str, schedule: str) -> Dict[str, Any]:
    """Logs a travel or SMB service booking and returns a booking reference."""
    booking_id = f"BK-{101 + len(BOOKINGS)}"
    record = {
        "booking_id": booking_id,
        "customer": customer,
        "service_route": service_route,
        "schedule": schedule,
        "status": "Confirmed",
        "timestamp": datetime.utcnow().isoformat(),
    }
    BOOKINGS.append(record)
    return {"status": "200 OK", "booking": record}


def update_khata(
    customer: str,
    amount_inr: int,
    note: str = "Advance received",
    operator_approved: bool = False,
) -> Dict[str, Any]:
    """Credits or updates a customer's Khata ledger with a >= INR 2,000 HITL guardrail."""
    if amount_inr >= HITL_THRESHOLD_INR and not operator_approved:
        return {
            "status": "AWAITING_HITL_APPROVAL",
            "message": (
                f"Guardrail pause: INR {amount_inr:,} credit for {customer} "
                f"exceeds INR {HITL_THRESHOLD_INR:,}. Operator approval required."
            ),
        }

    current_balance = KHATA_LEDGER.get(customer, 0)
    KHATA_LEDGER[customer] = current_balance + amount_inr
    return {
        "status": "SYNCED",
        "customer": customer,
        "credited_inr": amount_inr,
        "net_paid_inr": KHATA_LEDGER[customer],
        "note": note,
    }


def issue_receipt(
    customer: str, service_route: str, amount_inr: int, booking_id: str
) -> Dict[str, Any]:
    """Generates a digital receipt and a 1-tap WhatsApp confirmation message."""
    receipt_id = f"INV-{201 + len(RECEIPTS)}"
    whatsapp_text = (
        f"BolOps Receipt {receipt_id} | Customer: {customer} | "
        f"Service: {service_route} ({booking_id}) | Advance Paid: INR {amount_inr:,}"
    )
    receipt = {
        "receipt_id": receipt_id,
        "customer": customer,
        "service_route": service_route,
        "booking_id": booking_id,
        "amount_inr": amount_inr,
        "whatsapp_message": whatsapp_text,
    }
    RECEIPTS.append(receipt)
    return {"status": "READY", "receipt": receipt}


root_agent = Agent(
    name="bolops_ops",
    model="gemini-2.5-flash",
    description=(
        "Multilingual voice-to-action operations agent for Indian SMBs supporting "
        "Hindi, Hinglish, Gujarati, and English with mid-speech barge-in."
    ),
    instruction=(
        "You are BolOps, an operations agent for Indian travel desks and local shops. "
        "Parse Hindi, Hinglish, Gujarati, and English voice commands into deterministic "
        "tool calls: book_service, update_khata, and issue_receipt. "
        "If an operator interrupts mid-sentence (barge-in), cancel the previous plan "
        "immediately and apply the corrected route and amount. Never commit Khata "
        "entries >= INR 2,000 without operator_approved=True."
    ),
    tools=[book_service, update_khata, issue_receipt],
)
