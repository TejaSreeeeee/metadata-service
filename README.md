# Metadata Management Service

A FastAPI-based metadata management service for managing datasets, lineage relationships, and intelligent search with strict priority ordering.

## Features

- Create datasets with structured FQN format  
- Add column metadata  
- Manage lineage relationships with:
  - Cycle detection
  - Self-loop prevention
  - Duplicate prevention
- Intelligent search with strict priority ordering:
  1. Table name match
  2. Column name match
  3. Schema match
  4. Database match

## Tech Stack

- FastAPI
- SQLAlchemy
- SQLite
- Pydantic

## Installation

```bash
pip install -r requirements.txt
