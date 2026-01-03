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
# local_key_value_store MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import json
import threading
import time
from typing import Any, Optional
import os
import logging
import atexit

logging.basicConfig(
    filename="kv_store.log",
    level=logging.DEBUG,
    format='%(asctime)s - %(message)s'
)


# --------------------------------------------------
# key value store
# --------------------------------------------------
class KeyValueStore:
    def __init__(self, filename: str = "kv_store.json",
                 cleanup_interval: int = 60):
        self.filename = filename
        self.lock = threading.Lock()
        # type annotation improved
        self.store: dict[str, dict[str, Any]] = {}
        self._stop_cleanup = False
        self.cleanup_interval = cleanup_interval

        # Load persisted data when the instance is created
        self.load()

        self.cleanup_thread = threading.Thread(
            target=self._cleanup_loop,
            daemon=True,
            name="KV-Cleanup"
        )
        self.cleanup_thread.start()

        # Register for automatic persistence on exit
        atexit.register(self._atexit_handler)
    
    def _atexit_handler(self):
        self.persist()  # final save
        self._stop_cleanup = True
        if self.cleanup_thread.is_alive():
            self.cleanup_thread.join(timeout=2.0)
        print(f"KV Store shut down - data saved to {self.filename}")
    
    def _cleanup_loop(self):
        """Background expoired keys cleaner."""
        while not self._stop_cleanup:
            time.sleep(self.cleanup_interval)
            self._remove_expired_keys()

    def _remove_expired_keys(self) -> list[str]:
        """
        Remove expired keys - returns deleted keys for logging.
        """
        now = time.time()
        expired = []

        with self.lock:
            for key in list(self.store):    # safe iteration
                exp = self.store[key].get("expiration")
                if exp is not None and exp < now:
                    expired.append(key)
                    del self.store[key]
            
            if expired:
                # only persist when we actually removed something
                self.persist()
                logging.info(f"Cleaned up {len(expired)} " +
                             f"expired keys: {expired}")
            
            return expired
    
    def set(self, key: str, value: Any,
            ttl: Optional[int] = None) -> None:
        """
        Set a key-value pair with an opptional TTL.
        If TTL is provided, the key will expire after
        TTL seconds.
        """
        with self.lock:
            expiration = None
            if ttl is not None and ttl > 0:
                expiration = time.time() + ttl

            self.store[key] = {
                "value": value,
                "expiration": expiration
            }
            # still persist on every write
            self.persist()
    
    def get(self, key: str) -> Optional[Any]:
        """
        Get the value for a given key. If the key has
        expired, return None
        """
        with self.lock:
            if key not in self.store:
                return None
            
            item = self.store[key]
            exp = item.get("expiration")

            if exp is not None and exp < time.time():
                # Expired, so delete the key
                del self.store[key]
                # We just removed one key
                # we can persist later or in background
                # only if cleanup is active
                if self.cleanup_interval > 0:
                    # optional: can be debounced
                    self.persist()
                logging.debug(f"Key '{key}' expired and was " +
                              "removed")
                return None

            return item['value']
    
    def delete(self, key: str):
        """Returns True if key existed and was deleted."""
        with self.lock:
            existed = key in self.store
            if existed:
                del self.store[key]
        if existed:
            self.persist()
        return existed
    
    def persist(self):
        """Atomic-ish save using temp file + rename (safer)."""
        try:
            tmp_file = self.filename + ".tmp"

            # protect serialization too
            # with self.lock:
            data = json.dumps(self.store,
                                ensure_ascii=False,
                                indent=2)
            
            with open(tmp_file, 'w', encoding='utf-8') as f:
                f.write(data)
                f.flush()
                # very important on some systems
                os.fsync(f.fileno())
            
            # atomic on most filesystems
            os.replace(tmp_file, self.filename)
            logging.debug("Persisted successfully to " +
                          f"{self.filename}")
            
        except Exception as e:
            logging.error(f"Persist failed: {e}", exc_info=True)
            if os.path.exists(tmp_file):
                try:
                    os.unlink(tmp_file)
                except:
                    pass
    
    def load(self):
        """Load the store from a file."""
        if not os.path.exists(self.filename):
            logging.info("No persistence file found starting empty")
            return
        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                raw = f.read()
                if raw.strip(): # avoid json.loads(') error
                    self.store = json.loads(raw)
            logging.info(f"Loaded {len(self.store)} keys from disk")
        except Exception as e:
            logging.error(f"Failed to load store {e}",
                          exc_info=True)
            self.store = {} # fail-safe: start empty
    
    def clear(self):
        """Clear all data in the store."""
        # print("clear")
        # logging.debug("clear")
        with self.lock:
            self.store.clear()
            self.persist()
