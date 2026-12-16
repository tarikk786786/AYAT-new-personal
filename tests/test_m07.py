"""Tests for Milestone M07 Awareness and Recommendations."""

import pytest
from ayat.awareness.collector import AwarenessCollector, RecommendationEngine

def test_awareness_collector_and_recommendations():
    collector = AwarenessCollector()
    alerts = collector.fetch_local_advisories()
    assert len(alerts) > 0

    ranked = RecommendationEngine.rank_alerts(alerts, ["weather"])
    assert len(ranked) == len(alerts)
