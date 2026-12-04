.PHONY: selftest help

selftest:
	python -m lab.selftest

help:
	python -m lab.iaa_video --help
	python -m lab.prelabel_acceptance --help
	python -m lab.check_tracks --help
	python -m lab.check_dataset --help
	python -m lab.gold_compare --help
	python -m lab.make_clips --help
