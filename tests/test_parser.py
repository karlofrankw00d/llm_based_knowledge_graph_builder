from src.parsers.json_parser import parse_triples

def test_parse_valid():
    input_data = '[["Einstein", "developed", "Relativity"], ["Newton", "discovered", "Gravity"]]'
    triples = parse_triples(input_data)
    assert triples == [("Einstein", "developed", "Relativity"), ("Newton", "discovered", "Gravity")]
