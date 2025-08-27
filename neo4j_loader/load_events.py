# Push events extracted from DLT to Neo4j (stub)
from py2neo import Graph, Node, Relationship
import yaml, json

cfg = yaml.safe_load(open('config/neo4j.yaml'))
graph = Graph(cfg['uri'], auth=(cfg['user'], cfg['password']))

def load_events(events_json):
    # events_json: list of event dicts with event_id, company_id, type, score, published_at
    for ev in events_json:
        e = Node("Event", event_id=ev['event_id'], event_type=ev['type'], score=ev.get('score',0.0), published_at=ev.get('published_at'))
        graph.merge(e, "Event", "event_id")
        c = graph.nodes.match("Company", company_id=ev['company_id']).first()
        if c:
            graph.merge(Relationship(e, "AFFECTS", c))

if __name__ == '__main__':
    sample = [{'event_id':'E1','company_id':'AFF1','type':'SupplyDisruption','score':-0.6,'published_at':'2025-01-01'}]
    load_events(sample)
