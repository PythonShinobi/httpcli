# HTTPCLI

A command-line tool for communicating with HTTP servers, testing APIs, inspecting requests and responses, and learning how HTTP works.

---

# Overview

HTTPCLI is a developer-focused command-line application that makes it easy to interact with web servers directly from the terminal. The project is designed as both a practical development tool and an educational project for understanding HTTP, APIs, and web security.

The application can communicate with:

* Local development servers
* Public APIs
* Authentication servers
* Microservices
* Websites and web applications
* Custom servers built by the user

---

# Project Goals

The primary goals of HTTPCLI are:

* Simplify API testing from the terminal.
* Make debugging HTTP applications easier.
* Provide tools for inspecting requests and responses.
* Learn how HTTP communication works.
* Provide useful web security inspection features.
* Serve as a long-term personal development tool.

---

# Why This Project Exists

Developers often need to:

* Test API endpoints
* Inspect headers and cookies
* Send authenticated requests
* View JSON responses
* Debug server behaviour
* Check security configurations

While tools already exist for these tasks, this project aims to build a personalized command-line toolkit tailored to the developer's workflow and learning goals.

---

# Core Features

## HTTP Requests

Support for:

* GET
* POST
* PUT
* PATCH
* DELETE
* HEAD
* OPTIONS

Examples:

```bash
http get https://example.com
http post https://api.example.com/login
```

---

## Response Inspection

* Status codes
* Response headers
* Response body
* Pretty JSON formatting
* Response timing

---

## Authentication

Support for:

* Basic Authentication
* Bearer Tokens
* API Keys
* Cookies

Examples:

```bash
http auth bearer TOKEN
http auth basic username password
```

---

## Security Features

* Security header inspection
* Cookie inspection
* Redirect analysis
* JWT decoding
* CORS inspection

---

## Debugging Features

* Request tracing
* Raw request viewing
* Raw response viewing
* Saving responses to files

---

# Example Use Cases

## Testing a Flask Application

```bash
http get http://localhost:5000/posts
```

---

## Testing Login Endpoints

```bash
http post http://localhost:5000/login \
    username=admin \
    password=password
```

---

## Inspecting Website Headers

```bash
http headers https://example.com
```

---

## Calling Public APIs

```bash
http get https://api.github.com/users/octocat
```

---

# Project Structure

```text
httpcli/
│
├── main.py
├── commands/
├── core/
├── utils/
├── config/
├── tests/
├── README.md
├── FEATURES.md
├── COMMANDS.md
├── ARCHITECTURE.md
└── ROADMAP.md
```

---

# Minimum Viable Product (MVP)

Version 1 of HTTPCLI will include:

* GET requests
* POST requests
* Header inspection
* JSON formatting
* Request tracing

The goal is to create a usable tool as quickly as possible and expand it incrementally.

---

# Long-Term Vision

HTTPCLI should eventually become a personal developer toolkit capable of:

* Communicating with any HTTP server
* Testing APIs and web applications
* Debugging microservices
* Inspecting security configurations
* Managing saved requests and environments
* Serving as a learning platform for HTTP and web security concepts

---

# Technologies

The project will initially be built using:

* Python
* requests
* click
* rich
* python-dotenv
* pytest

---

# Development Philosophy

1. Build small features first.
2. Keep commands simple.
3. Make output easy to read.
4. Focus on practical usefulness.
5. Learn by building.

---

# License

This project is intended as a personal learning and development tool and may later be released as an open-source project.
