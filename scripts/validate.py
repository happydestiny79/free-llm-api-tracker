#!/usr/bin/env python3
"""
Simple validation script for free LLM API providers.
Tests OpenAI-compatible endpoints and updates last_verified timestamps.
"""

import json
import os
import sys
from datetime import datetime
from openai import OpenAI
import requests

PROVIDERS_FILE = "data/providers.json"

def test_openai_compatible(provider):
    """Test a provider using OpenAI client if possible."""
    api_key = os.getenv(provider.get("api_key_env", ""))
    if not api_key:
        return False, "No API key in env"

    try:
        client = OpenAI(
            base_url=provider["base_url"],
            api_key=api_key,
        )
        # Use first available model
        model = provider["models"][0] if provider.get("models") else "gpt-3.5-turbo"
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": "ping"}],
            max_tokens=5,
        )
        return True, f"OK ({len(response.choices[0].message.content)} chars)"
    except Exception as e:
        return False, str(e)[:100]

def main():
    with open(PROVIDERS_FILE) as f:
        data = json.load(f)

    updated = False
    today = datetime.now().strftime("%Y-%m-%d")

    for provider in data["providers"]:
        success, msg = test_openai_compatible(provider)
        if success:
            if provider.get("last_verified") != today:
                provider["last_verified"] = today
                updated = True
            print(f"✅ {provider['name']}: {msg}")
        else:
            print(f"❌ {provider['name']}: {msg}")

    if updated:
        with open(PROVIDERS_FILE, "w") as f:
            json.dump(data, f, indent=2)
        print("\nUpdated providers.json with new timestamps.")
    else:
        print("\nNo timestamp changes needed.")

if __name__ == "__main__":
    main()