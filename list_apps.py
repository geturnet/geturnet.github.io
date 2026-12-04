import os
import requests

API_KEY = os.getenv("APPETIZE_API_KEY", "tok_n7275f75szlujtpl6e423bqdpi")
BASE_URL = "https://api.appetize.io/v1/apps"


def get_all_apps(api_key: str) -> list[dict]:
    apps = []
    params = {}
    headers = {"X-API-KEY": api_key}

    while True:
        resp = requests.get(BASE_URL, headers=headers, params=params, timeout=30)
        resp.raise_for_status()
        payload = resp.json()

        batch = payload.get("data", [])
        apps.extend(batch)

        next_key = payload.get("nextKey")
        if not payload.get("hasMore") or not next_key:
            break
        params["nextKey"] = next_key

    return apps


if __name__ == "__main__":
    all_apps = get_all_apps(API_KEY)
    print(f"Total aplikasi: {len(all_apps)}")
    for app in all_apps:
        print(
            f"- [{app.get('platform')}] {app.get('name')} "
            f"(publicKey: {app.get('publicKey')}, version: {app.get('appVersionName')})"
        )
