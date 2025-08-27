def test_dummy_event():
    from utils.nlp_utils import dummy_event_extractor
    ev = dummy_event_extractor('factory fire at supplier')
    assert 'event_type' in ev
