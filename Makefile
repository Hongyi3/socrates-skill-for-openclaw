.PHONY: validate render-assets

validate:
	python3 scripts/validate_skill.py
	python3 scripts/validate_repo.py

render-assets:
	python3 scripts/render_visuals.py
