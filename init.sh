#!/bin/sh
set -e

echo ">>> Checking model mistral..."
ollama pull mistral || echo ">>> Could not pull mistral or already exists"

echo ">>> Starting Ollama server..."
exec ollama serve