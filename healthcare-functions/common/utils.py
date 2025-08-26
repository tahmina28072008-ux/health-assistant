import json
from flask import make_response

def corsify(body: dict, status: int = 200):
    resp = make_response(json.dumps(body), status)
    resp.headers["Content-Type"] = "application/json"
    resp.headers["Access-Control-Allow-Origin"] = "*"
    resp.headers["Access-Control-Allow-Methods"] = "POST, OPTIONS"
    resp.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
    return resp

def is_cx_webhook_request(payload: dict) -> bool:
    return isinstance(payload, dict) and ("fulfillmentInfo" in payload or "sessionInfo" in payload)

def cx_text(text: str): return {"text": {"text": [text]}}
def cx_chips(options): return {"payload":{"richContent":[[{"type":"chips","options":[{"text":o} for o in options]}]]]}}

def cx_response(text, chips=None):
    msgs=[cx_text(text)]
    if chips: msgs.append(cx_chips(chips))
    return {"fulfillment_response":{"messages":msgs}}

def plain_response(text, chips=None):
    out={"text":text}
    if chips: out["buttons"]=[{"title":c,"payload":c} for c in chips]
    return out
