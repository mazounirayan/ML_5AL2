PYTHON ?= .venv/bin/python

.PHONY: install data test run notebooks clean

install:
	python3.12 -m venv .venv
	$(PYTHON) -m pip install --upgrade pip
	$(PYTHON) -m pip install -r requirements.txt

data:
	$(PYTHON) scripts/generate_adult_demo.py

test: data
	$(PYTHON) scripts/smoke_test.py

run:
	$(PYTHON) -m jupyter lab

notebooks:
	PYTHON=$(PYTHON) bash scripts/run_notebooks.sh

clean:
	find notebooks -name '*.ipynb' -print0 | xargs -0 $(PYTHON) -m jupyter nbconvert --ClearOutputPreprocessor.enabled=True --inplace
