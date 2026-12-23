import os
import requests

API = "https://api.github.com"
BADGES = {
    "real": "🔴 Real failure",
    "flaky": "🟡 Flaky test",
    "infra": "🔵 Infrastructure issue",
}


def pr_number_from_payload(payload):
    prs = payload.get("workflow_run", {}).get("pull_requests") or []
    return prs[0]["number"] if prs else None


def build_body(record):
    badge = BADGES.get(record["verdict"], record["verdict"])
    return (
        f"## {badge}\n\n"
        f"**Confidence:** {record['confidence']:.0%}\n\n"
        f"**Reason:** {record['reason']}\n\n"
        f"~~~~\n{record['log_excerpt']}\n~~~~\n"
    )


def post_comment(repo, pr_number, record):
    if not pr_number:
        return None
    response = requests.post(
        f"{API}/repos/{repo}/issues/{pr_number}/comments",
        headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"},
        json={"body": build_body(record)},
        timeout=10,
    )
    response.raise_for_status()
    return response.json()["html_url"]