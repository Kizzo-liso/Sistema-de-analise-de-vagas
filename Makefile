all: build

build:
	docker-compose up --build

start:
	docker-compose up

stop:
	docker-compose down

init-db:
	scripts/init_db.sh

test:
	docker-compose run backend pytest

e2e-test:
	docker-compose run frontend npm run test:e2e

.PHONY: all build start stop init-db test e2e-test