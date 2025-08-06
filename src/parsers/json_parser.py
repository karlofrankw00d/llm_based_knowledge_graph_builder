import json

def parse_triples(response):
    try:
        triples = json.loads(response)
        return [tuple(t) for t in triples]
    except:
        return []
