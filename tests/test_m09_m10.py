"""Tests for Milestones M09 (Mobile & Calling) and M10 (Evolution)."""

from ayat.communication.pairing import MobilePairingManager
from ayat.evolution.learner import EvolutionLearner, TraceRecord

def test_mobile_pairing():
    manager = MobilePairingManager()
    token = manager.generate_pairing_challenge("iphone_1")
    assert token is not None
    assert manager.verify_pairing("iphone_1", token) is True
    assert manager.verify_pairing("iphone_1", "wrong_token") is False

def test_evolution_learner():
    learner = EvolutionLearner()
    learner.record_trace(TraceRecord(trace_id="tr_1", task_type="chat", success=True, latency_ms=120.0))
    analysis = learner.analyze_traces()
    assert analysis["total_traces"] == 1
    assert analysis["success_rate"] == 1.0
