import pytest
from unittest.mock import patch
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

@patch("app.integrations.sonarqube.SonarQubeClient.get_quality_gate")
def test_sonar_quality_gate(mock_quality_gate):
    mock_quality_gate.return_value = {"projectStatus": {"status": "OK"}}
    resp = client.get("/tasks/sonar/quality-gate")
    assert resp.status_code == 200
    assert resp.json()["projectStatus"]["status"] == "OK"

@patch("app.integrations.sonarqube.SonarQubeClient.get_issues")
def test_sonar_issues(mock_issues):
    mock_issues.return_value = {"issues": [{"severity": "BLOCKER"}]}
    resp = client.get("/tasks/sonar/issues")
    assert resp.status_code == 200
    assert isinstance(resp.json()["issues"], list)
