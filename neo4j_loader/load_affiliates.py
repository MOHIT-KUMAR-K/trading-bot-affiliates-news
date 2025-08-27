# Script to load affiliate edges from CSV/10-K parsed output (stub)
from py2neo import Graph, Node, Relationship
import csv, yaml

cfg = yaml.safe_load(open('config/neo4j.yaml'))
graph = Graph(cfg['uri'], auth=(cfg['user'], cfg['password']))

def load_affiliates(csv_path):
    # CSV: parent_company_id,affiliate_company_id,relationship,dep_pct,criticality
    with open(csv_path) as fh:
        reader = csv.DictReader(fh)
        for r in reader:
            a = Node("Company", company_id=r['affiliate_company_id'])
            p = Node("Company", company_id=r['parent_company_id'])
            graph.merge(a, "Company", "company_id")
            graph.merge(p, "Company", "company_id")
            rel = Relationship(a, r['relationship'], p, dep_pct=float(r.get('dep_pct',0)), criticality=float(r.get('criticality',1.0)))
            graph.merge(rel)

if __name__ == '__main__':
    load_affiliates('data/affiliates.csv')
