default:
	@cat makefile

env:  # using 3.12 because 3.13 wants to use jupyter-book 2, and there's issues right now
	python3.12 -m venv env; . env/bin/activate; pip install --upgrade pip

update: env                            # requirements.txt calls out jupyter-book<2 to be compatible with python3.12
	. env/bin/activate; pip install -r requirements.txt

jbook:
	jupyter-book

DS5111:
	jupyter-book create DS5111/
