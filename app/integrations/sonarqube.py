
import os
import requests


class SonarQubeClient:
    BASE_URL = "https://sonarcloud.io/api"

    def __init__(self):
        self.token = os.getenv("SONAR_TOKEN")
        self.project_key = os.getenv("SONAR_PROJECT_KEY")

        if not self.token:
            raise ValueError("SONAR_TOKEN is missing")

        if not self.project_key:
            raise ValueError("SONAR_PROJECT_KEY is missing")

    def get_quality_gate(self):
        response = requests.get(
            f"{self.BASE_URL}/qualitygates/project_status",
            params={"projectKey": self.project_key},
            auth=(self.token, ""),
            timeout=20
        )

        response.raise_for_status()
        return response.json()

    def get_issues(self):
        response = requests.get(
            f"{self.BASE_URL}/issues/search",
            params={
                "componentKeys": self.project_key,
                "ps": 100
            },
            auth=(self.token, ""),
            timeout=20
        )

        response.raise_for_status()
        return response.json()
