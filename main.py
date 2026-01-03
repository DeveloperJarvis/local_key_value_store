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
# main MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import argparse
import time
import sys
from local_key_value_store import KeyValueStore
import logging

logging.basicConfig(
    filename="kv_store.log",
    level=logging.DEBUG,
    format='%(asctime)s - %(message)s'
)


def print_header():
    print("Local Key-Value Store (Mini Redis)")
    print("==================================")
    print(
        "A simple key_value store with TTL and " + 
        "persistence\n"
    )


def parse_arguments():
    # print("parse_arguments")
    # logging.debug("parse_arguments")
    parser = argparse.ArgumentParser(
        description="Local Key-Value Store CLI " +
            "(Mini Redis)"
    )

    # Adding commands for the CLI
    parser.add_argument("command",
        choices=["set", "get", "delete", "clear",
            "persist", "load", "exit"],
        help="Command to execute")
    parser.add_argument("key", nargs="?",
        help="Key for storing or retrieving data")
    parser.add_argument("value", nargs="?",
        help="Value for the key")
    parser.add_argument("--ttl", type=int,
        help="TTL (Time-To-Live) in seconds for the key")
    return parser.parse_args()


def handle_set(store, key, value, ttl=None):
    # print("handle_set")
    # logging.debug("handle_set")
    if not key or not value:
        print("Error: Both key and value must be provided.")
        return
    store.set(key, value, ttl)
    print(
        f"Set key '{key}' with value '{value}' and " +
        f"TTL={ttl}"
    )
    logging.debug(
        f"Set key '{key}' with value '{value}' and " +
        f"TTL={ttl}"
    )


def handle_get(store, key):
    # print("handle_get")
    # logging.debug("handle_get")
    if not key:
        print("Error: Key must be provided.")
        return
    value = store.get(key)
    if value is None:
        print(f"Key '{key}' not found or has expired.")
    else:
        print(f"Key '{key}' has value: {value}")


def handle_delete(store, key):
    # print("handle_delete")
    # logging.debug("handle_delete")
    if not key:
        print("Error: Key must be provided.")
        return
    store.delete(key)
    print(f"Key '{key}' deleted.")


def handle_clear(store):
    # print("handle_clear")
    # logging.debug("handle_clear")
    store.clear()
    print("All keys cleared.")


def handle_persist(store):
    # print("handle_persist")
    # logging.debug("handle_persist")
    store.persist()
    print(f"Data persisted to {store.filename}")


def handle_load(store):
    # print("handle_load")
    # logging.debug("handle_load")
    store.load()
    print(f"Data loaded from {store.filename}")


def persist_on_exit(store):
    # print("persist_on_exit")
    # logging.debug("persist_on_exit")
    store.persist()
    print(f"Data persisted to {store.filename}")


def handle_exit(store):
    # print("handle_exit")
    # logging.debug("handle_exit")
    store.persist()
    print("Exiting program and saving data...")
    sys.exit(0)


def main():
    print_header()

    # Initialize the key-value store
    store = KeyValueStore()

    # Parse the command-line arguments
    args = parse_arguments()

    # Debug: print parsed arguments
    # print(f"Parsed arguments: {args}")

    # Execute the appropriate command
    if args.command == "set":
        if args.key and args.value:
            # if TTL is provided
            if args.ttl:
                handle_set(store, args.key, args.value,
                       args.ttl)
            # if TTL is not provided, use the default
            else:
                handle_set(store, args.key, args.value)
    elif args.command == "get":
        if args.key:
            handle_get(store, args.key)
    elif args.command == "delete":
        if args.key:
            handle_delete(store, args.key)
    elif args.command == "clear":
        handle_clear(store)
    elif args.command == "persist":
        handle_persist(store)
    elif args.command == "load":
        handle_load(store)
    elif args.command == "exit":
        handle_exit(store)


if __name__ == "__main__":
    main()
