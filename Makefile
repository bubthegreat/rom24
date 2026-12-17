# Every gate that needs no game: ruff (format, lint, imports, annotations,
# docstrings) and ty (types). No image is built, and nothing is published, unless it passes.
check:
	uv run ruff format --check .
	uv run ruff check .
	uv run ty check src tools --error-on-warning

# Write every file as `check` wants it: the format, the order of the imports.
format:
	uv run ruff check . --select I --fix
	uv run ruff format .

# One image for each game: stock ROM, and KBK. VERSION is the tag the
# overlays in k8s/ name; ArgoCD's image updater rolls pyrom-dev and pyrom-prod
# as soon as a higher pyrom tag is pushed.
VERSION ?= 0.0.1-alpha4

build: check
	docker build --build-arg PACKS=core -t bubthegreat/pyrom:$(VERSION) -t bubthegreat/pyrom:latest .
	docker build --build-arg PACKS=kbk -t bubthegreat/pyrom-kbk:$(VERSION) -t bubthegreat/pyrom-kbk:latest .

push: build
	docker push bubthegreat/pyrom:$(VERSION)
	docker push bubthegreat/pyrom:latest
	docker push bubthegreat/pyrom-kbk:$(VERSION)
	docker push bubthegreat/pyrom-kbk:latest

deploy: push
	kubectl config use-context homelab-k3s
	kubectl apply -k k8s/overlays/prod

deploy-dev: push
	kubectl config use-context homelab-k3s
	kubectl apply -k k8s/overlays/dev

deploy-staging: push
	kubectl config use-context homelab-k3s
	kubectl apply -k k8s/overlays/staging

install-deps:
	uv sync

run-local:
	@echo "Running pyrom locally..."
	uv run rom24

test:
	uv run pytest tests/

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete

.PHONY: check format build push deploy deploy-dev deploy-staging install-deps run-local test clean

