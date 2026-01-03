# --------------------------------------------------
# -*- Python -*- Compatibility Header
#
# Copyright (C) 2023 Developer Jarvis (Pen Name)
#
# This file is part of the Local Key-Value Store (Mini Redis) Library. This library is free
# software; you can redistribute it and/or modify it under the
# terms of the GNU General Public License as published by the
# Free Software Foundation; either version 3, or (at your option)
# any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#
# Local Key-Value Store (Mini Redis) - A key-value storage with TTL and persistence
#                       Skills: serialization, networking, concurrency
#
# Author: Developer Jarvis (Pen Name)
# Contact: https://github.com/DeveloperJarvis
#
# --------------------------------------------------

# --------------------------------------------------
# test_local_key_value_store MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import unittest
import time
import os
from local_key_value_store import KeyValueStore


# --------------------------------------------------
# test key value store
# --------------------------------------------------
class TestKeyValueStore(unittest.TestCase):
    def setUp(self):
        """Setup the test environment."""
        self.store = KeyValueStore("test_kv_store.json")
    
    def tearDown(self):
        """Cleanup after each test."""
        if os.path.exists("test_kv_store.json"):
            os.remove("test_kv_store.json")
    
    def test_set_and_get(self):
        """Test setting and getting key-value pairs."""
        self.store.set("name", "Developer Jarvis")
        self.assertEqual(
            self.store.get("name"), "Developer Jarvis"
        )
    
    def test_ttl_expiration(self):
        """Test that a key expires after TTL."""
        self.store.set("temp_key", "temporary_value",
                       ttl=2)
        time.sleep(3)   # Wait for the key to explore
        self.assertIsNone(self.store.get("temp_key"))
    
    def test_delete_key(self):
        """Test deleting a key."""
        self.store.set("key_to_delete", "some_value")
        self.store.delete("key_to_delete")
        self.assertIsNone(self.store.get("key_to_delete"))
    
    def test_key_not_found(self):
        """Test accessing a key that doesn't exist."""
        self.assertIsNone(self.store.get(
            "non_existent_key"
        ))
    
    def test_overwrite_key(self):
        """Test overwriting an existing key."""
        self.store.set("key", "value_1")
        # Overwrite the key
        self.store.set("key", "value_2")
        self.assertEqual(self.store.get("key"), "value_2")
    
    def test_persistence(self):
        """Test data persistence across restarts."""
        self.store.set("persistent_key", "value_to_persist")
        del self.store
        store_new_instance = KeyValueStore(
            "test_kv_store.json"
        )
        self.assertEqual(
            store_new_instance.get("persistent_key"),
            "value_to_persist"
        )
    
    def test_clear_store(self):
        """Test clearing the store."""
        self.store.set("clear_key", "value")
        self.store.clear()
        self.assertIsNone(self.store.get(""),
                          "empty_key_value")
    
    def test_edge_cases_empty_key(self):
        """
        Test setting a value with an empty string as a 
        key.
        """
        self.store.set("", "empty_key_value")
        self.assertEqual(
            self.store.get(""), "empty_key_value"
        )
    
    def test_edge_case_large_value(self):
        """Test storing a large value."""
        large_value = "x" * 10**6 # 1 million characters
        self.store.set("large_key", large_value)
        self.assertEqual(
            self.store.get("large_key"),
            large_value
        )
    
    # def test_edge_case_large_ttl(self):
    #     """
    #     Test setting a key with an extremely large TTL.
    #     """
    #     self.store.set("long_ttl_key", "value", ttl=10**6)
    #     self.assertEqual(
    #         self.store.get("long_ttl_key"), "value"
    #     )
    
    def test_edge_case_negative_ttl(self):
        """Test setting a key with a negative TTL."""
        self.store.set("negtive_ttl_key", "value", ttl=-1)
        self.assertIsNone(self.store.get(
            "negative_ttl_key"
        ))

if __name__ == "__main__":
    print("here")
    unittest.main()
