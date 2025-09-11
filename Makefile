# Makefile для TRX Energy Subleasing Bot

.PHONY: help install run test lint clean docker-build docker-run docker-stop

# Переменные
PYTHON := python3
PIP := pip3
DOCKER_IMAGE := trx-energy-bot
DOCKER_CONTAINER := trx-energy-bot-container

# Помощь
help:
	@echo "Доступные команды:"
	@echo "  install      - Установить зависимости"
	@echo "  run          - Запустить бота локально"
	@echo "  test         - Запустить тесты"
	@echo "  lint         - Проверить код линтером"
	@echo "  clean        - Очистить временные файлы"
	@echo "  docker-build - Собрать Docker образ"
	@echo "  docker-run   - Запустить в Docker"
	@echo "  docker-stop  - Остановить Docker контейнер"

# Установка зависимостей
install:
	$(PIP) install -r requirements.txt
	$(PIP) install -e .

# Запуск бота
run:
	$(PYTHON) -m src.bot

# Запуск тестов
test:
	$(PYTHON) -m pytest tests/ -v

# Проверка кода (если установлен ruff)
lint:
	@if command -v ruff >/dev/null 2>&1; then \
		ruff check src/ tests/; \
	else \
		echo "ruff не установлен. Установите: pip install ruff"; \
	fi

# Очистка
clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf .pytest_cache/
	rm -rf build/
	rm -rf dist/

# Сборка Docker образа
docker-build:
	docker build -t $(DOCKER_IMAGE) .

# Запуск в Docker
docker-run:
	docker run -d \
		--name $(DOCKER_CONTAINER) \
		--env-file .env \
		$(DOCKER_IMAGE)

# Остановка Docker контейнера
docker-stop:
	docker stop $(DOCKER_CONTAINER) || true
	docker rm $(DOCKER_CONTAINER) || true

# Перезапуск Docker контейнера
docker-restart: docker-stop docker-run

# Просмотр логов Docker контейнера
docker-logs:
	docker logs -f $(DOCKER_CONTAINER)

# Вход в Docker контейнер
docker-shell:
	docker exec -it $(DOCKER_CONTAINER) /bin/bash
