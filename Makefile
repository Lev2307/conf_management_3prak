PY = python
UVM = src/main.py

.PHONY: spec-test copy-test

spec-test:
	$(PY) $(UVM) assemble programs/spec_tests.csv spec_tests.bin --test

copy-test:
	$(PY) $(UVM) assemble programs/copy_array.csv copy.bin
	$(PY) $(UVM) run copy.bin dump.xml 2000 2016
