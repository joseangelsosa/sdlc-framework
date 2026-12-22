"""Ejecuta unittest y escribe un informe independiente de la salida de la suite."""

import json
import os
import sys
import unittest


def test_ids(suite):
    if isinstance(suite, unittest.TestSuite):
        for test in suite:
            yield from test_ids(test)
    else:
        yield suite.id()


class ReportingResult(unittest.TextTestResult):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.started = set()
        self.states = {}
        self.issues = []

    def mark(self, test, state):
        parent = getattr(test, "test_case", test)
        name = parent.id()
        if name not in self.started:
            self.issues.append(f"{state}: {name}")
        elif self.states.get(name) not in {"failed", "unexpected_success"}:
            self.states[name] = state

    def startTest(self, test):
        name = test.id()
        if name in self.started:
            self.issues.append(f"Identificador repetido: {name}")
        self.started.add(name)
        super().startTest(test)

    def addSuccess(self, test):
        super().addSuccess(test)
        if self.states.get(test.id()) is None:
            self.mark(test, "passed")

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self.mark(test, "failed")

    def addError(self, test, err):
        super().addError(test, err)
        self.mark(test, "failed")

    def addSkip(self, test, reason):
        super().addSkip(test, reason)
        self.mark(test, "skipped")

    def addExpectedFailure(self, test, err):
        super().addExpectedFailure(test, err)
        self.mark(test, "expected_failure")

    def addUnexpectedSuccess(self, test):
        super().addUnexpectedSuccess(test)
        self.mark(test, "unexpected_success")

    def addSubTest(self, test, subtest, err):
        super().addSubTest(test, subtest, err)
        if err is not None:
            self.mark(test, "failed")


class ReportingRunner(unittest.TextTestRunner):
    resultclass = ReportingResult

    def run(self, test):
        inventory = list(test_ids(test))
        result = super().run(test)
        entries = []
        for name in inventory:
            entries.append({"id": name, "started": name in result.started,
                            "state": result.states.get(name, "not_run")})
        report = {"version": 1, "runner": "unittest", "complete": True,
                  "tests_run": result.testsRun, "tests": entries, "issues": result.issues}
        with open(sys.argv[1], "w", encoding="utf-8") as stream:
            json.dump(report, stream, ensure_ascii=False)
        return result


if __name__ == "__main__":
    # Igualar la ruta inicial de `python -m unittest` cuando Python la permite.
    if not getattr(sys.flags, "safe_path", False) and not sys.flags.isolated:
        sys.path[0] = os.getcwd()
    unittest.main(module=None, argv=["python -m unittest", *sys.argv[2:]], testRunner=ReportingRunner)
