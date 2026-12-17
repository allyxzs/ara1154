.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1154 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1154 demo
grafico:
	./bin/ara1154 grafico assets/grafico.svg
serve:
	./bin/ara1154 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1154 grafico /tmp/ara1154-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1154-grafico-check.svg
	./bin/ara1154 demo > /dev/null
	./bin/ara1154 plan exemplo/plano.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
