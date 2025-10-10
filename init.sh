#!/bin/sh
set -e

# MODELS="mistral llama2:13b neural-chat"

echo ">>> Starting Ollama server in background..."
ollama serve &
SERVER_PID=$!

echo ">>> Waiting for Ollama server to be ready..."
until curl -s http://localhost:11434 > /dev/null 2>&1; do
  sleep 1
done

for m in $MODELS; do
  echo ">>> Pulling $m..."
  ollama pull "$m" || echo ">>> Could not pull $m or already exists"
done

echo ">>> Bringing Ollama server (PID $SERVER_PID) to foreground..."
wait $SERVER_PID
