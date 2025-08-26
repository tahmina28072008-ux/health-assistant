from flask import Request
import os, sys
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "common"))
from utils import corsify, is_cx_webhook_request, cx_response, plain_response

def handler(request: Request):
    if request.method == "OPTIONS": return corsify({})
    data = request.get_json(silent=True) or {}
    chips = ["Dr. Smith — 10:00", "Dr. Lee — 11:00", "Any provider — today pm"]
    body = cx_response("Let’s book your appointment. Pick a slot:", chips) if is_cx_webhook_request(data) \
           else plain_response("Let’s book your appointment. Pick a slot:", chips)
    return corsify(body)
