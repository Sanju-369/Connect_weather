
# Resilient IP & Data Tracker

A practical, robust Python command-line tool built using **HTTPX** to demonstrate production-grade API communication, defensive error handling, and structured request configurations.

## 💡 Why This Project?

When learning network requests in Python, it is easy to write scripts that work perfectly under ideal conditions. However, in production environments, networks are unstable, APIs rate-limit users, servers crash, and requests drop. 

This project was built to bridge the gap between "scripts that work on my machine" and **production-ready HTTP integration**. Instead of ignoring network realities, this application is engineered to anticipate failures, manage latency, identity itself securely, and handle exceptions gracefully.

### Problems Solved:
1. **The Infinite Hang Problem:** Without proper timeouts, a stalled server can cause a Python application to freeze indefinitely. This project enforces absolute connection and read limits.
2. **Silent HTTP Failures:** If a server returns an error status (like `500 Internal Server Error`), typical code keeps running as if nothing happened. This tool explicitly converts bad statuses into manageable exceptions.
3. **Cryptic Stack Traces:** Raw network errors are often complex and unreadable for end-users. This project uses exception chaining to bubble up clean, high-level errors while preserving debugging history.
4. **Anonymity Rejection:** Many web servers block automated requests that lack identification. This tool configures standard request identity to avoid instant blocks.

---

## 🛠️ Concepts Learned & How They Connect

Every line of code in this project acts as a direct application of core HTTP core concepts:

### 1. HTTP GET & POST Methods
* **Concept:** `GET` is used to fetch data safely without side effects; `POST` is used to send or submit payloads to update a remote resource.
* **Connection to Project:** * `.get()` connects to `ipapi.co` to pull real-time geographic data based on the public IP.
  * `.post()` connects to `httpbin.org` to send a structured JSON telemetry log of your learning progress.

### 2. Request Headers & User-Agent
* **Concept:** Metadata sent alongside a request to provide context (format expectations, authentication, client identity).
* **Connection to Project:** A explicit `HEADERS` dictionary is passed containing an `Accept` payload and a custom `User-Agent`. This tells the target servers exactly who we are and what format we require (`application/json`).

### 3. Timeout Configurations
* **Concept:** Hard restrictions on how long a client waits to connect to a host or receive data packets before cutting the cord.
* **Connection to Project:** Implemented using `httpx.Timeout(5.0, connect=2.0)`. This protects the application from hanging by failing fast if a network route is congested or down.

### 4. Advanced HTTPX Client Mechanics
* **Concept:** Utilizing connection pooling instead of top-level standalone function calls for resource efficiency.
* **Connection to Project:** Uses the `with httpx.Client() as client` context manager structure. This opens a socket pool once, executes multiple requests efficiently, and guarantees that network connections close cleanly even if errors pop up mid-execution.

### 5. Status Validation & Error Handling
* **Concept:** Checking response metadata to ensure communication succeeded before trying to process the response body.
* **Connection to Project:** Uses `response.raise_for_status()` inside a strict multi-tier `try/except` block. This catches fine-grained network issues (`TimeoutException`, `HTTPStatusError`) rather than using a generic blanket catch-all.

### 6. Exception Chaining (`raise ... from`)
* **Concept:** Intercepting a low-level, implementation-specific error and wrapping it inside a meaningful high-level exception without erasing the root cause timeline.
* **Connection to Project:** When a catastrophic `httpx.RequestError` happens, we explicitly trigger a clean `RuntimeError("Failed to connect...") from req_err`. This provides a pristine error statement for logs while keeping the true underlying network stack trace accessible via the `.__cause__` property.

---

## 🚀 Quick Start & Usage

### Prerequisites
Ensure you have `httpx` installed in your environment:
