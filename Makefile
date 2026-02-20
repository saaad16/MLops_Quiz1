# Change this from 'python' to 'python3' or 'py'
PY = py

.PHONY: preprocess train all clean
setup:
	pip install -r requirements.txt

preprocess:
	$(PY) src/preprocess.py

train:
	$(PY) src/train.py

all: preprocess train
	@echo "Full Pipeline Execution Complete."