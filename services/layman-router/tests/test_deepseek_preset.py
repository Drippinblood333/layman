from __future__ import annotations

import json

import httpx
import pytest
from layman_router.classify import classify_task
from layman_router.config import BUNDLED_CONFIG_PATH, REPO_CONFIG_PATH, load_config
from layman_router.provider import UpstreamProvider
from layman_router.routing import apply_route, decide_route


@pytest.fixture(autouse=True)
def preset_environment(monkeypatch):
    monkeypatch.delenv("LAYMAN_ROUTER_CONFIG", raising=False)
    monkeypatch.delenv("LAYMAN_ROUTER_UPSTREAM_BASE_URL", raising=False)
    monkeypatch.setenv("LAYMAN_ROUTER_PRESET", "deepseek")


def test_deepseek_preset():
    config = load_config()
    assert config.upstream_base_url == "https://api.deepseek.com"
    assert config.price_version == "deepseek-peak-2027-01-02"
    assert {
        tier: (spec.model, spec.reasoning_effort, spec.verbosity, spec.max_output_tokens)
        for tier, spec in config.tiers.items()
    } == {
        "fast": ("deepseek-flash", "none", "low", 800),
        "balanced": ("deepseek-flash", "high", "low", 1500),
        "deep": ("deepseek-v4-pro", "max", "medium", 2500),
    }
    for tier, spec in config.tiers.items():
        assert spec.pricing.model_dump(exclude_none=True) == {
            "input_per_million": 1.32 if tier == "deep" else 0.30,
            "cached_input_per_million": 0.044 if tier == "deep" else 0.006,
            "output_per_million": 3.96 if tier == "deep" else 1.20,
        }


@pytest.mark.parametrize(("task", "tier", "model", "effort"), [
    ("Summarize the release notes", "fast", "deepseek-flash", "none"),
    ("实现一个小函数", "balanced", "deepseek-flash", "high"),
    ("请审查生产环境支付认证数据库迁移的安全风险", "deep", "deepseek-v4-pro", "max"),
])
async def test_deepseek_auto_route(task, tier, model, effort):
    config = load_config()
    payload = {"model": "auto", "input": task}
    decision = decide_route(classify_task(payload, config), config)
    assert decision.route_tier == tier
    assert decision.selected_model == model
    assert decision.reasoning_effort == effort
    assert decision.policy_version == "heuristic-v1"
    assert decision.calibration_state == "heuristic_uncalibrated"

    def upstream(request):
        assert request.method == "POST"
        assert str(request.url) == "https://api.deepseek.com/responses"
        body = json.loads(request.content)
        assert body["model"] == model
        assert body["reasoning"]["effort"] == effort
        return httpx.Response(200, json={})

    provider = UpstreamProvider(config.upstream_base_url, transport=httpx.MockTransport(upstream))
    await provider.post(apply_route(payload, decision), {})


def test_unknown_preset(monkeypatch):
    monkeypatch.setenv("LAYMAN_ROUTER_PRESET", "missing")
    with pytest.raises(ValueError, match="LAYMAN_ROUTER_PRESET.*missing"):
        load_config()


def test_explicit_config_precedes_preset(monkeypatch, tmp_path):
    custom = tmp_path / "custom.yaml"
    custom.write_text(BUNDLED_CONFIG_PATH.read_text().replace("api.openai.com", "custom.test"))
    monkeypatch.setenv("LAYMAN_ROUTER_PRESET", "missing")
    monkeypatch.setenv("LAYMAN_ROUTER_CONFIG", str(custom))
    assert load_config().upstream_base_url == "https://custom.test/v1"
    assert load_config(BUNDLED_CONFIG_PATH).upstream_base_url == "https://api.openai.com/v1"


def test_preset_allows_env_overrides(monkeypatch):
    monkeypatch.setenv("LAYMAN_ROUTER_UPSTREAM_BASE_URL", "https://custom.test")
    config = load_config()
    assert config.upstream_base_url == "https://custom.test"
    assert config.tiers["fast"].model == "deepseek-flash"


def test_unset_preset_keeps_defaults(monkeypatch, tmp_path):
    monkeypatch.delenv("LAYMAN_ROUTER_PRESET")
    assert load_config() == load_config(REPO_CONFIG_PATH)
    monkeypatch.setattr("layman_router.config.REPO_CONFIG_PATH", tmp_path / "missing.yaml")
    assert load_config() == load_config(BUNDLED_CONFIG_PATH)
