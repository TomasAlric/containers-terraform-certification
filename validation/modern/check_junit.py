"""Validate the exact Terraform test inventory, including an otherwise successful empty run."""
from collections import Counter
from pathlib import Path
import sys
from xml.etree import ElementTree as ET


SUITES = {
    "aws-plan": ("tests/topology-plan.tftest.hcl", "plan_topology"),
    "aws-overrides": ("tests/topology-overrides.tftest.hcl", "apply_isolated_overrides"),
    "cross-variable": ("tests/capacity.tftest.hcl", "accept_boundary reject_below_minimum reject_above_maximum"),
    "dynamic": ("tests/contract.tftest.hcl", "candidate_source"),
}


def validate(kind, path):
    filename, expected = SUITES[kind]
    root = ET.parse(path).getroot()
    suites = root.findall("testsuite")
    if root.tag != "testsuites" or len(suites) != 1 or suites[0].get("name") != filename:
        raise ValueError("Suíte Terraform ausente, duplicada ou inesperada.")
    suite = suites[0]
    cases = suite.findall("testcase")
    required = Counter((filename, name) for name in expected.split())
    actual = Counter((case.get("classname"), case.get("name")) for case in cases)
    if actual != required or len(list(root.iter("testcase"))) != len(cases):
        raise ValueError(f"Inventário divergente. Esperados {sum(required.values())}, encontrados {len(cases)}.")
    if any(root.find(".//" + tag) is not None for tag in ("failure", "error", "skipped")):
        raise ValueError("O JUnit contém falha, erro ou skip.")
    for node in (suite, root):
        if node is suite or "tests" in node.attrib:
            if node.get("tests") != str(len(cases)):
                raise ValueError("Quantidade declarada de testes divergente.")
        if any(node.get(key, "0") != "0" for key in ("failures", "errors", "skipped")):
            raise ValueError("O JUnit declara falha, erro ou skip.")
    return len(cases)


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in SUITES:
        sys.exit("Uso: python3 check_junit.py aws-plan|aws-overrides|cross-variable|dynamic arquivo.xml")
    try:
        count = validate(sys.argv[1], Path(sys.argv[2]))
    except (ET.ParseError, OSError, ValueError) as error:
        sys.exit(f"FAIL: {error}")
    print(f"{sys.argv[1]} · {count} testes obrigatórios aprovados")
