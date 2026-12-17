.PHONY: build test demo grafico serve assets check clean
build:
	python3 -m compileall -q src
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1110 demo
grafico:
	./bin/ara1110 grafico assets/grafico.svg
serve:
	./bin/ara1110 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1110 grafico /tmp/ara1110-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1110-grafico-check.svg
	./bin/ara1110 demo > /dev/null
	./bin/ara1110 semana exemplo/semana.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
