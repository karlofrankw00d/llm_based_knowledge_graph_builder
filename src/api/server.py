from fastapi import FastAPI, Body
from src.core.extractor import extract_knowledge
from src.parsers.json_parser import parse_triples
from src.graph.graph_builder import build_graph, visualize_graph

app = FastAPI()

@app.post("/extract")
def extract_entities(text: str = Body(...)):
    raw = extract_knowledge(text)
    triples = parse_triples(raw)
    G = build_graph(triples)
    visualize_graph(G)
    return {"triples": triples}
