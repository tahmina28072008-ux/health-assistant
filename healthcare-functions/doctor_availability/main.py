from flask import Request
import os, sys
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "common"))
from utils import corsify, is_cx_webhook_request, cx_response, plain_response

def handler(request: Request):
    if request.method == "OPTIONS": return corsify({})
    data = request.get_json(silent=True) or {}
    chips = ["Today morning", "Today afternoon", "Tomorrow", "Next week"]
    body = cx_response("Available slots:", chips) if is_cx_webhook_request(data) \
           else plain_response("Available slots:", chips)
    return corsify(body)
