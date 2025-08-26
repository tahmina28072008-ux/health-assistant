from flask import Request
import os, sys
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "common"))
from utils import corsify, is_cx_webhook_request, cx_response, plain_response

def handler(request: Request):
    if request.method == "OPTIONS": return corsify({})
    data = request.get_json(silent=True) or {}
    chips = ["Book Appointment", "Nurse Callback", "Emergency Info"]
    body = cx_response("I can help route you based on your symptoms.", chips) if is_cx_webhook_request(data) \
           else plain_response("I can help route you based on your symptoms.", chips)
    return corsify(body)
