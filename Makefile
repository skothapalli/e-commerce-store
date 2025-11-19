setup:
	docker-compose up --build

run:
	docker-compose up

test:
	docker-compose exec backend pytest

deploy:
	docker-compose up --build -d