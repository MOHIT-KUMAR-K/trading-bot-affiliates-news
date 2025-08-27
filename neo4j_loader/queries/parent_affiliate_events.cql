MATCH (p:Company {company_id:$parent})<- [r]-(a:Company)
MATCH (e:Event)-[:AFFECTS]->(a)
RETURN a.company_id AS affiliate, type(r) AS rel, r.dep_pct AS dep_pct, r.criticality AS criticality, e.event_type AS etype, e.score AS score, e.published_at AS published_at
ORDER BY e.published_at DESC
