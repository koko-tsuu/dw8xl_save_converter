import urllib.request
import json
from config import CURRENT_VERSION


GITHUB_API = "https://api.github.com/repos/koko-tsuu/dw8xl_save_converter/releases/latest"


def version_tuple(version):
    version = version.lstrip("v")

    return tuple(
        int(part)
        for part in version.split(".")
    )


def check_for_updates():
    try:
        request = urllib.request.Request(
            GITHUB_API,
            headers={
                "Accept": "application/vnd.github+json",
                "User-Agent": "Dynasty Warriors 8 XL Save File Converter"
            }
        )

        with urllib.request.urlopen(request, timeout=5) as response:
            data = json.loads(response.read().decode("utf-8"))

        latest_version = data["tag_name"].lstrip("v")
        release_url = data["html_url"]

        if version_tuple(latest_version) > version_tuple(CURRENT_VERSION):
            return {
                "update_available": True,
                "latest_version": latest_version,
                "release_url": release_url
            }

        return {
            "update_available": False,
            "latest_version": latest_version,
            "release_url": release_url
            
        }

    except Exception as e:
        print("Update check failed:", e)

        return {
            "update_available": False,
            "latest_version": None,
            "release_url": None
        }