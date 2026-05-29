all:
	@python3 examshell.py

grade:
	@python3 examshell.py grade $(EX)

.PHONY: all grade
