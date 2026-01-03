# LLD of **Local Key-Value Store (Mini Redis)**

### 1. **System Overview**

This key-value store will allow users to:

- **Store and retrieve key-value pairs.**
- Set a **TTL** for each key, after which the key will be automatically deleted.
- Support **persistence**, i.e., saving data to disk so that it can be restored when the server restarts.

### 2. **Core Features**

#### a) **Key-Value Storage**

- You need a **dictionary** or similar data structure to store key-value pairs.
- Each **key** will be mapped to a **value** and potentially to a **TTL** (expiration time).

#### b) **TTL (Time-to-Live)**

- For each key-value pair, you store an expiration timestamp.
- Use a **timestamp** when inserting or updating a key, and check for expiration when accessing the value.
- If the key has expired, it should be automatically deleted when accessed.

#### c) **Persistence**

- After data is written or modified, it should be saved to a disk file (e.g., **JSON**, **SQLite**, or **binary format**).
- You need a mechanism to **reload data** from this file when the store is initialized or restarted.
- You may use a **write-through** strategy, where every write operation updates the file.

---

### 3. **Key Concepts**

#### a) **Serialization**

- **Serialization** converts data structures into a storable format (e.g., JSON, Pickle, or a custom binary format).
- You'll serialize the key-value pairs to save them in a file for persistence.
- Use Python’s **JSON** module or **Pickle** for serialization, or create your own format for efficiency.

#### b) **Concurrency**

- The store should be thread-safe if you expect multiple threads to access or modify the store at the same time.
- Python provides the **`threading`** and **`queue`** modules to handle basic concurrency.
- You’ll need to implement **locking** (e.g., using **`threading.Lock`**) to ensure that only one thread can modify the data at a time.

---

### 4. **Modules/Components**

1. **Key-Value Store Class**:

   - **Data structure**: A dictionary or similar for storing the data.
   - **TTL Management**: For each key, you store both the value and its expiration time.
   - **Concurrency Handling**: Use locks to ensure thread-safety.
   - **Serialization**: Methods for saving/loading the store to/from a file.

2. **Persistence Mechanism**:

   - When data is written to the store, serialize it and write it to disk.
   - On startup, load the data from the disk and re-initialize the in-memory store.

3. **Expiry Handler**:

   - A background thread or timer can periodically check for expired keys and remove them.
   - You can also check for expiration every time a key is accessed.

4. **Network Interface (Optional)**:

   - If you want this to be a networked key-value store (like Redis), you'll need a **network server** (using Python's **`socket`** module).
   - You'll need to handle incoming requests and route them to your key-value store methods.
   - You can build a simple **command-line interface (CLI)** for interaction or implement a more complex **protocol** (e.g., **RESP** like Redis).

---

### 5. **Design Decisions**

#### a) **Data Structures**

- Use a **dictionary** to store keys and values in memory.
- Each entry in the dictionary can be a tuple containing the **value** and the **expiration time** (if set).

#### b) **Expiration Management**

- Expired keys can either be:

  - **Removed immediately** when accessed.
  - **Lazy deletion**: Deleted periodically by a background thread or when a key is accessed.

#### c) **Persistence Formats**

- **JSON**: Simple to implement, human-readable, but may not be the most efficient for large data.
- **Pickle**: Can handle more complex data types but is not human-readable and potentially insecure if loading untrusted data.
- **SQLite**: A lightweight database that allows structured storage with better performance for larger datasets.

---

### 6. **Example Workflow**

- **Inserting a key-value pair**:
  When a key is inserted, store its value and calculate the expiration time based on the TTL. If TTL is set to `None`, it doesn’t expire.

- **Retrieving a key**:
  When retrieving a key, check if it has expired. If it has, return an error or `None`. If not, return the value.

- **Persistence**:

  - When the store is closed or periodically, serialize the data to a file.
  - On startup, deserialize the file back into memory.

---

### 7. **Advanced Features to Consider (Optional)**

1. **Eviction Policy**:

   - Implement an eviction policy for when the memory limit is reached (e.g., **Least Recently Used (LRU)**).

2. **Replication**:

   - For a distributed system, you could add **replication** where changes to one store are propagated to others.

3. **Persistence Format Optimization**:

   - Implement **write-ahead logging (WAL)** for better data integrity in case of crashes.

---

### 8. **Challenges**

- **Concurrency**: Managing access from multiple threads or clients can be tricky. Use thread-safe mechanisms like locks or queues.
- **Performance**: Serialization and deserialization can add overhead, especially with large data. Optimizing the data format or caching mechanisms is crucial for high-performance.
- **Handling Expiration Efficiently**: Deciding how and when to check for expired keys is important. Too frequent checks can impact performance, while infrequent checks might leave expired data in memory.

### Explanation of Key Components:

1. **KeyValueStore Class:**

   - **set(key, value, ttl=None):** Stores a key-value pair, with an optional TTL (expiration time).
   - **get(key):** Retrieves the value for a given key, checking if it has expired.
   - **delete(key):** Removes a key from the store.
   - **persist():** Serializes the store to a file for persistence.
   - **load():** Loads the store data from a file when the instance is created.
   - **clear():** Clears all data from the store.

2. **Unit Tests:**

   - **test_set_and_get:** Verifies basic storing and retrieving of key-value pairs.
   - **test_ttl_expiration:** Verifies that keys expire after their TTL has passed.
   - **test_delete_key:** Verifies the ability to delete keys from the store.
   - **test_key_not_found:** Verifies that a non-existent key returns `None`.
   - **test_overwrite_key:** Verifies that setting a key with the same name overwrites the existing value.
   - **test_persistence:** Verifies that data is persisted and reloaded correctly after a restart.
   - **test_clear_store:** Verifies the ability to clear the entire store.
   - **test_edge_case_empty_key:** Tests setting an empty string as a key.
   - **test_edge_case_large_value:** Verifies storing and retrieving large values.
   - **test_edge_case_large_ttl:** Verifies setting keys with very large TTL values.
   - **test_edge_case_negative_ttl:** Verifies that keys with negative TTL values are immediately deleted.

### How to Run the Tests

1. Save the Python implementation and the test cases in a file, say `key_value_store.py`.
2. Save the test cases in a separate file, say `test_key_value_store.py`.
3. Run the tests with `unittest`:

```bash
python -m unittest test_key_value_store.py
```

This will run all the test cases and output the results.

---

### Key Points:

- The store supports **TTL** for key expiration, and it uses **JSON** for **serialization** and **persistence**.
- The **unit tests** cover basic functionality and edge cases, such as negative TTL, large values, and file persistence.
- The code is **thread-safe**, thanks to the use of `threading.Lock`.
- The **persistence mechanism** ensures that data is saved to disk and reloaded when the store is restarted.

### 2. **Explanation of `main.py`**

- **`argparse` Module:** This is used to parse the command-line arguments, making it easy to execute different commands like `set`, `get`, `delete`, etc.
- **Command Functions:** Each command (e.g., `set`, `get`, `delete`) has a corresponding function that is called when that command is executed.
- **Handling TTL:** The `--ttl` argument is optional. When provided, it sets the expiration time for the key.
- **Persistence and Loading:** The `persist` and `load` commands help you save and restore the data in the store from a file.

### 3. **Commands Overview**

You can run this script via the CLI with different commands. Here’s how you can use it:

#### 1. **Set a Key-Value Pair:**

- Usage:

  ```bash
  python main.py set <key> <value> --ttl <seconds>
  ```

- Example:

  ```bash
  python main.py set username Developer --ttl 3600
  ```

- This will set the key `username` with value `Developer` and a TTL of 1 hour.

#### 2. **Get a Value by Key:**

- Usage:

  ```bash
  python main.py get <key>
  ```

- Example:

  ```bash
  python main.py get username
  ```

- This will fetch the value associated with the `username` key.

#### 3. **Delete a Key:**

- Usage:

  ```bash
  python main.py delete <key>
  ```

- Example:

  ```bash
  python main.py delete username
  ```

- This will delete the key `username`.

#### 4. **Clear All Keys:**

- Usage:

  ```bash
  python main.py clear
  ```

- Example:

  ```bash
  python main.py clear
  ```

- This will remove all keys from the store.

#### 5. **Persist Data:**

- Usage:

  ```bash
  python main.py persist
  ```

- Example:

  ```bash
  python main.py persist
  ```

- This will persist the current key-value store to disk.

#### 6. **Load Data:**

- Usage:

  ```bash
  python main.py load
  ```

- Example:

  ```bash
  python main.py load
  ```

- This will load the data from the persisted file.

#### 7. **Exit:**

- Usage:

  ```bash
  python main.py exit
  ```

- Example:

  ```bash
  python main.py exit
  ```

- This will exit the CLI.

---

### 4. **Running the Application**

1. **Save the `main.py` and the `key_value_store.py` in the same directory** (or adjust the import path as necessary).
2. Run the script using the command line by passing different commands to interact with the store.

### Example Usage:

#### Set a Key-Value Pair with TTL:

```bash
python main.py set name "John Doe" --ttl 10
```

#### Get the Value for a Key:

```bash
python main.py get name
```

#### Delete a Key:

```bash
python main.py delete name
```

#### Clear the Store:

```bash
python main.py clear
```

---

### 5. **Enhancements to Consider**

- **CLI Help:** `argparse` already provides basic help (`python main.py --help`), but you could add more complex features like listing all keys, checking TTL status, etc.
- **Error Handling:** Further error handling could be added to ensure robustness in edge cases, such as invalid input formats or missing arguments.
