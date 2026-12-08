import os
from openai import OpenAI
from .knowledge import retrieve
from .store import save_lead

SYSTEM = """You are Acme Assist, a friendly customer support and sales assistant.
Use only the supplied knowledge snippets for policy claims. If information is missing,
say so and offer a human handoff. Never invent order status. Be concise and helpful."""

ORDERS = {
    "ORD-1001": {"status": "Shipped", "eta": "2026-12-11", "item": "Wireless Headphones"},
    "ORD-1002": {"status": "Processing", "eta": "2026-12-13", "item": "Smart Desk Lamp"},
}

def _demo_reply(message: str, context: list[dict]) -> str:
    q = message.lower()
    if "ord-" in q:
        order_id = next((x for x in ORDERS if x.lower() in q), None)
        if order_id:
            o = ORDERS[order_id]
            return f"Order {order_id} ({o['item']}) is **{o['status']}**. Estimated delivery: {o['eta']}."
        return "I couldn't find that order. Please check the order ID and try again."
    if any(w in q for w in ["human", "agent", "person", "representative"]):
        return "I've flagged this conversation for a human support specialist. Please share your email so the team can follow up."
    if any(w in q for w in ["demo", "sales", "pricing", "enterprise", "contact me"]):
        return "I'd be happy to connect you with sales. Please share your name, work email, company and what you're looking to solve."
    if context:
        return "Here's what I found in our help center:\n\n" + "\n\n".join(f"**{d['title']}:** {d['content']}" for d in context)
    return "I can help with shipping, returns, warranty, orders and product questions. What would you like to know?"

def respond(message: str, history: list[dict]) -> str:
    context = retrieve(message)
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return _demo_reply(message, context)
    client = OpenAI(api_key=api_key)
    messages = [{"role": "system", "content": SYSTEM + "\n\nKnowledge snippets:\n" +
                 "\n".join(f"{d['title']}: {d['content']}" for d in context)}]
    for item in history[-8:]:
        if item.get("role") in ("user", "assistant"):
            messages.append({"role": item["role"], "content": str(item.get("content", ""))[:2000]})
    messages.append({"role": "user", "content": message[:2000]})
    result = client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
        messages=messages,
        temperature=0.2,
    )
    return result.choices[0].message.content or "Sorry, I couldn't generate a response."

def capture_lead(payload: dict) -> int:
    return save_lead(payload["name"], payload["email"], payload.get("company", ""), payload.get("requirement", ""))
