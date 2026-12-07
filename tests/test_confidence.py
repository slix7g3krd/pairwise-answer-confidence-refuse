import pytest
import ai.confidence as mod

CASES = [
    ("cnf_confidence_tier", (1,)),
    ("cnf_source_verify", (1,)),
    ("cnf_conflict_hint", (1,)),
    ("cnf_original_match", (1,)),
    ("cnf_unknown_refuse", (1,)),
    ("cnf_uncertainty_label", (1,)),
    ("load_confidence", (1,)),
    ("build_confidence", (1,)),
    ("render_confidence", (1,)),
    ("validate_confidence", (1,)),
    ("metrics_confidence", (1,)),
    ("audit_confidence", (1,)),
    ("fallback_confidence", (1,)),
    ("determinism_confidence", (1,)),
    ("replay_confidence", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
