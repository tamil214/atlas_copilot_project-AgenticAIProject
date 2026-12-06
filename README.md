# Atlas Copilot

An enterprise support and knowledge copilot.

## Project Overview

Atlas Copilot aims to ingest support tickets
and documents, answer questions with citations,
and eventually coordinate AI agents.

## Prerequisites

- Python 3.12
- uv

## Setup

Clone the repository and enter the folder.

Install dependencies:

uv sync --locked

## Run

uv run atlas --version

## Testing

uv run pytest

## Code Quality

uv run ruff check .
uv run ruff format --check .

## Architecture

Architecture documentation will be
expanded in upcoming project milestones.