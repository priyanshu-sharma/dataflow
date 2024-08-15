start:
	docker-compose -f dev/docker-compose.yaml up -d

stop:
	docker-compose -f dev/docker-compose.yaml down