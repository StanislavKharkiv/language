# Translater with Ollama

## useful commands 

#### 1. run:
	docker-compose up -d --build

#### down:
	docker-compose down

#### logs-ollama:
	docker-compose logs -f ollama

#### logs-app:
	docker-compose logs -f ollama-python

#### pull-mistral:
	docker-compose exec ollama ollama pull mistral

##### init.sh:
    make pull ollama models and run ollama server
