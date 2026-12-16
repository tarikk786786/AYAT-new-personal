"""Comprehensive tests for M02 through M05 features."""

import pytest
from ayat.models.gateway import ModelGateway, ModelRequest
from ayat.brain.graph import TurnOrchestrator
from ayat.voice.controller import VoiceController, VoiceState
from ayat.memory.personal_context import PersonalContextService
from ayat.capabilities.registry import CapabilityRegistry, CapabilityDescriptor

def test_model_gateway_and_orchestrator():
    gateway = ModelGateway()
    req = ModelRequest(prompt="Hello AYAT")
    res = gateway.generate(req)
    assert res.content is not None
    assert res.model_name is not None

    orch = TurnOrchestrator(gateway=gateway)
    turn = orch.process_turn("t1", "How are you?")
    assert turn["response"] is not None

def test_voice_controller():
    vc = VoiceController()
    assert vc.state == VoiceState.IDLE
    vc.transition(VoiceState.SPEAKING)
    assert vc.state == VoiceState.SPEAKING
    vc.interrupt()
    assert vc.state == VoiceState.LISTENING

def test_personal_context():
    pcs = PersonalContextService()
    pcs.set_fact("user_name", "Tarik", category="identity")
    assert pcs.get_fact("user_name") == "Tarik"
    assert len(pcs.list_facts()) == 1

def test_capability_registry():
    registry = CapabilityRegistry()
    desc = CapabilityDescriptor(id="calc", version="1.0", description="Calculator")
    registry.register(desc, lambda x, y: x + y)
    res = registry.execute("calc", 2, 3)
    assert res == 5
