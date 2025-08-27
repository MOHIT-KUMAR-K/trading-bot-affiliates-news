# Export entities/events to Neo4j (stub)
from py2neo import Graph
import yaml, os

cfg = yaml.safe_load(open('config/neo4j.yaml'))
graph = Graph(cfg['uri'], auth=(cfg['user'], cfg['password']))

# TODO: read from Delta / Parquet and push nodes/edges
print('Connect to Neo4j at', cfg['uri'])
