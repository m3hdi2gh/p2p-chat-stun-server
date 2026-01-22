import json
from typing import Any, Dict

def dumps(obj: Dict[str, Any]) -> str:
    return json.dumps(obj, ensure_ascii=False)

def loads(s: str) -> Dict[str, Any]:
    return json.loads(s)
