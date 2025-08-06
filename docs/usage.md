# Usage Guide

1. Run `uvicorn src.api.server:app --reload`
2. POST to `/extract` with raw text.
3. Returns extracted triples and shows a knowledge graph.