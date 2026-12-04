import runpy

import pytest


def test_script_execution(capsys: pytest.CaptureFixture[str]) -> None:
    runpy.run_module("src.fizzbuzz", run_name="__main__")

    captured = capsys.readouterr()
    output = captured.out.splitlines()

    assert len(output) == 100
    assert output[0] == "1"
    assert output[-1] == "Buzz"
    assert captured.err == ""
