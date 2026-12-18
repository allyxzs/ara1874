.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1874 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1874 demo
grafico:
	./bin/ara1874 grafico assets/grafico.svg
serve:
	./bin/ara1874 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1874 grafico /tmp/ara1874-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1874-grafico-check.svg
	./bin/ara1874 demo > /dev/null
	./bin/ara1874 plan exemplo/passes.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
