# Local Key-Value Store (Mini Redis)

A simple key-value storage solution with support for **TTL (Time-to-Live)** and **persistence**. This project aims to replicate the behavior of Redis, focusing on core functionalities like serialization, networking, and concurrency in Python.

This library provides:

- **Key-Value storage**
- **TTL support** for automatic key expiration
- **Persistence** through data serialization to a disk file

## Table of Contents

1. [Features](#features)
2. [Installation](#installation)
3. [Usage](#usage)
4. [API Reference](#api-reference)
5. [License](#license)
6. [Contributing](#contributing)
7. [Author](#author)

---

## Features

- **Key-Value Storage**: Store arbitrary key-value pairs with ease.
- **TTL (Time-to-Live)**: Automatically delete keys when they expire.
- **Persistence**: Automatically save data to disk and reload on startup.
- **Concurrency Support**: Thread-safe operations for multiple concurrent clients.
- **Serialization**: Uses JSON/Pickle for saving and loading data.

---

## Installation

To install the **Local Key-Value Store (Mini Redis)**, follow these steps:

1. **Clone the repository**:

   ```bash
   git clone https://github.com/DeveloperJarvis/simple_alarm_clock.git
   cd simple_alarm_clock
   ```

2. **Install dependencies**:

   If you have **pip** installed, run:

   ```bash
   pip install -r requirements.txt
   ```

   Otherwise, you can install any necessary dependencies manually:

   - `json` or `pickle` (for serialization)
   - `threading` (for concurrency)

3. **Install in editable mode** (if you plan to modify the code directly):

   ```bash
   pip install -e .
   ```

---

## Usage

Once installed, you can start using the key-value store. Below is a sample Python code demonstrating its usage.

### Example

```python
from mini_redis import KeyValueStore

# Create a new key-value store instance
kv_store = KeyValueStore()

# Set key-value pairs
kv_store.set("name", "Developer Jarvis", ttl=60)  # TTL of 60 seconds
kv_store.set("age", 25)

# Get values by keys
print(kv_store.get("name"))  # Output: Developer Jarvis
print(kv_store.get("age"))   # Output: 25

# Wait for 60 seconds and the key "name" will expire
```

### Key Operations

- **set(key, value, ttl=None)**: Store a value with an optional TTL (in seconds).
- **get(key)**: Retrieve the value for the given key. Returns `None` if the key does not exist or has expired.
- **delete(key)**: Delete a key manually from the store.
- **persist()**: Save the current store to disk (serialization).
- **load()**: Load the data back from the disk on startup.

---

## API Reference

### KeyValueStore Class

#### `KeyValueStore.set(key, value, ttl=None)`

Store a key-value pair in the store.

- `key` (str): The key to store.
- `value` (any): The value to store (can be any Python object).
- `ttl` (int, optional): The time-to-live in seconds for the key. If `None`, the key does not expire.

#### `KeyValueStore.get(key)`

Retrieve the value for the given key.

- `key` (str): The key to retrieve.
- Returns: The value associated with the key, or `None` if the key does not exist or has expired.

#### `KeyValueStore.delete(key)`

Delete a key manually from the store.

- `key` (str): The key to delete.

#### `KeyValueStore.persist()`

Save the key-value store to disk.

#### `KeyValueStore.load()`

Load the key-value store from disk (useful on startup to restore persisted data).

---

## License

This project is licensed under the **GNU General Public License v3.0**. See the [LICENSE](https://www.gnu.org/licenses/gpl-3.0.html) file for details.

---

## Contributing

Feel free to open issues and pull requests if you want to contribute. Here are the basic steps to contribute:

1. Fork the repository.
2. Create a feature branch (`git checkout -b feature-branch`).
3. Commit your changes (`git commit -am 'Add new feature'`).
4. Push to your branch (`git push origin feature-branch`).
5. Open a pull request.

---

## Author

- **Developer Jarvis** (Pen Name)
- Contact: [GitHub Profile](https://github.com/DeveloperJarvis)

---

### Thank you for using the **Local Key-Value Store (Mini Redis)**!
