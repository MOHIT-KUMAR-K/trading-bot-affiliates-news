# Stubs for NER, sentiment, and event extraction
def dummy_ner(text):
    # returns list of (entity, span_start, span_end)
    return []

def dummy_event_extractor(text):
    # returns dict: {'event_type':'unknown','score':0.0,'materiality':0.0}
    return {'event_type':'unknown','score':0.0,'materiality':0.0}
