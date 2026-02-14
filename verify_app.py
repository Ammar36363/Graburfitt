import urllib.request
import urllib.error

BASE_URL = "http://127.0.0.1:8000"

def check_url(path):
    url = f"{BASE_URL}{path}"
    try:
        with urllib.request.urlopen(url) as response:
            status = response.status
            content = response.read(50) # Read first 50 bytes
            print(f"GET {path}: {status}")
            print(f"Content Preview: {content}")
    except urllib.error.HTTPError as e:
        print(f"GET {path}: {e.code}")
    except urllib.error.URLError as e:
        print(f"GET {path}: FAILED - {e.reason}")

print("Checking URLs...")
check_url("/")
check_url("/static/css/style.css")
