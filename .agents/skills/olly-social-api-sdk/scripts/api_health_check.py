#!/usr/bin/env python3
"""
Olly Social API connectivity check.
Usage: OLLY_API_KEY=xxx python3 scripts/api_health_check.py
"""
import os
import sys

try:
    import requests
except ImportError:
    print("error: requests not installed. Run: pip install requests")
    sys.exit(1)

BASE = os.environ.get("OLLY_API_BASE", "https://api.olly.social/v1")
API_KEY = os.environ.get("OLLY_API_KEY", "")


def main():
    print("=== Olly Social API Health Check ===")
    print()

    if not API_KEY:
        print("❌ OLLY_API_KEY not set")
        print("   Generate key: https://www.olly.social/dashboard")
        print("   Profile → Keys and Access → Generate Key")
        print("   export OLLY_API_KEY='your_key'")
        sys.exit(1)

    print(f"base_url: {BASE}")
    print(f"api_key: {'*' * 8}{API_KEY[-4:] if len(API_KEY) > 4 else '****'}")
    print()

    headers = {"Authorization": f"Bearer {API_KEY}"}
    endpoints = ["/health", "/status", "/me"]

    for path in endpoints:
        try:
            resp = requests.get(f"{BASE}{path}", headers=headers, timeout=10)
            if resp.status_code == 200:
                print(f"✅ {path} — API reachable and authenticated")
                if resp.text:
                    print(f"   response: {resp.text[:200]}")
                print()
                print("=== Check Complete ===")
                return
            if resp.status_code == 401:
                print(f"❌ {path} — authentication failed (check API key)")
                sys.exit(1)
            if resp.status_code == 404:
                print(f"⚠️  {path} — not found (trying next path)")
                continue
            print(f"⚠️  {path} — status {resp.status_code}")
            print(f"   body: {resp.text[:200]}")
        except requests.ConnectionError:
            print(f"❌ Cannot reach {BASE}{path}")
            print("   Check network and OLLY_API_BASE env var")
            sys.exit(1)
        except requests.Timeout:
            print(f"❌ Request timed out for {path}")

    print()
    print("⚠️  No standard health endpoint responded — API may use different paths")
    print("   Confirm base URL with Olly docs or support: https://docs.olly.social")
    print()
    print("=== Check Complete ===")


if __name__ == "__main__":
    main()
