# Workflow

The environment variable `DEPS_IMAGE` contains the Docker image with all dependencies pre-installed.
**All project code and tests MUST run inside this container:**

```bash
docker run --rm -v "$(pwd):/repo" -w /repo "$DEPS_IMAGE" python3 -m pytest tests/legacy_tests/test_yaml.py::test_composer::scan-document-end-bug.data tests/legacy_tests/test_yaml.py::test_composer::spec-05-03.data tests/legacy_tests/test_yaml.py::test_composer::spec-07-10.data tests/legacy_tests/test_yaml.py::test_composer::spec-08-13.data tests/legacy_tests/test_yaml.py::test_composer::spec-08-15.data tests/legacy_tests/test_yaml.py::test_composer::spec-10-05.data tests/legacy_tests/test_yaml.py::test_composer::spec-10-07.data tests/legacy_tests/test_yaml.py::test_composer::spec-10-09.data tests/legacy_tests/test_yaml.py::test_composer::spec-10-10.data tests/legacy_tests/test_yaml.py::test_composer::spec-10-11.data tests/legacy_tests/test_yaml.py::test_composer::spec-10-13.data tests/legacy_tests/test_yaml.py::test_composer::spec-10-14.data tests/legacy_tests/test_yaml.py::test_constructor_types::construct-null.data tests/legacy_tests/test_yaml.py::test_constructor_types::construct-python-object.data tests/legacy_tests/test_yaml.py::test_constructor_types::construct-timestamp.data tests/legacy_tests/test_yaml.py::test_constructor_types::timestamp-bugs.data tests/legacy_tests/test_yaml.py::test_implicit_resolver::yaml11.schema -xvs
```

Do NOT `pip install` on the host — the container already has everything.
Make sure all tests passed after making changes.
