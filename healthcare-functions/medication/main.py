from flask import Request
import os, sys
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "common"))
from utils import corsify, is_cx_webhook_request, cx_response, plain_response

def handler(request: Request):
    if request.method == "OPTIONS": return corsify({})
    data = request.get_json(silent=True) or {}
    chips = ["Dosage", "Interactions", "Side Effects", "Notices"]
    body = cx_response("Here’s general medication info (demo).", chips) if is_cx_webhook_request(data) \
           else plain_response("Here’s general medication info (demo).", chips)
    return corsify(body)
