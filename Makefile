.PHONY: validate check build build-md build-tex pdf progress clean category-guides

FILE ?=

validate:
	@test -n "$(FILE)" || (echo "Usage: make validate FILE=path/to/requirement.md" && exit 1)
	python3 scripts/validate-requirement.py "$(FILE)"

check:
	python3 scripts/build-package.py --validate-only

build:
	python3 scripts/build-package.py

build-md:
	python3 scripts/build-package.py --format md

build-tex:
	python3 scripts/build-package.py --format tex

pdf:
	python3 scripts/build-package.py --format tex
	cd output && pdflatex requirements-package.tex && pdflatex requirements-package.tex

progress:
	python3 scripts/progress-dashboard.py

category-guides:
	python3 scripts/sync-category-guides.py

clean:
	rm -rf output
