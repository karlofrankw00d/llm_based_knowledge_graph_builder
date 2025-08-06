from src.core.extractor import extract_knowledge
from src.parsers.json_parser import parse_triples
from src.graph.graph_builder import build_graph, visualize_graph

if __name__ == "__main__":
    text = "Marie Curie discovered Polonium and Radium. She won the Nobel Prize."
    response = extract_knowledge(text)
    triples = parse_triples(response)
    graph = build_graph(triples)
    visualize_graph(graph)
