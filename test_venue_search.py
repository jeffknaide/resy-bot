#!/usr/bin/env python3
"""
Test venue search functionality by searching for L'Artusi
"""

import json
import sys

from resy_bot.logging import logging
from resy_bot.models import ResyConfig
from resy_bot.manager import ResyManager

logger = logging.getLogger(__name__)
logger.setLevel("INFO")


def test_venue_search(credentials_path: str, restaurant_name: str):
    """Test searching for a restaurant and getting its venue ID"""

    # Load credentials
    print(f"Loading credentials from {credentials_path}")
    with open(credentials_path, "r") as f:
        config_data = json.load(f)

    config = ResyConfig(**config_data)
    manager = ResyManager.build(config)

    # Search for venue
    print(f"\nSearching for restaurant: '{restaurant_name}'")
    try:
        venue_id = manager.get_venue_id(restaurant_name)
        print(f"\n✓ SUCCESS!")
        print(f"Restaurant: {restaurant_name}")
        print(f"Venue ID: {venue_id}")
        return venue_id
    except ValueError as e:
        print(f"\n✗ FAILED: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    credentials_path = "credentials.json"
    restaurant_name = "semma"

    test_venue_search(credentials_path, restaurant_name)
