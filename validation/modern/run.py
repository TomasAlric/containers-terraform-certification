#!/usr/bin/env python3
"""Execute the versioned Terraform 1.17 fixtures and validate their JUnit reports."""

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

from check_junit import SUITES, validate


FIXTURES = Path(__file__).resolve().parent / "fixtures"
TERRAFORM_VERSION = "1.17.3"
AWS_PROVIDER = "registry.terraform.io/hashicorp/aws"
DYNAMIC_CASES = ("fresh_sha", "tag_rc", "sha_sha", "tag_sha_upgrade")
JUNIT_FILES = {
    "aws-plan.xml": "aws-plan",
    "aws-overrides.xml": "aws-overrides",
    "cross-variable.xml": "cross-variable",
    **{f"{name}.xml": "dynamic" for name in DYNAMIC_CASES},
}


def check(condition, message):
    if not condition:
        raise RuntimeError(message)


def environment(scratch):
    """Construct an explicit process environment without inheriting AWS or GitHub credentials."""
    config = scratch / "no-user-settings.tfrc"
    config.write_text("")
    clean = {
        key: value for key, value in os.environ.items()
        if key in {"PATH", "LANG", "LC_ALL", "TMPDIR", "SYSTEMROOT", "SSL_CERT_FILE", "SSL_CERT_DIR"}
    }
    clean.update(
        AWS_CONFIG_FILE=os.devnull,
        AWS_SHARED_CREDENTIALS_FILE=os.devnull,
        AWS_EC2_METADATA_DISABLED="true",
        CHECKPOINT_DISABLE="1",
        TF_IN_AUTOMATION="true",
        TF_CLI_CONFIG_FILE=str(config),
        GIT_CONFIG_NOSYSTEM="1",
        GIT_CONFIG_GLOBAL=os.devnull,
        GIT_TERMINAL_PROMPT="0",
    )
    return clean


def invoke(command, directory, env):
    result = subprocess.run(command, cwd=directory, env=env, capture_output=True, text=True, timeout=180)
    if result.returncode:
        # These logs come only from the local fixtures and credential-free subprocesses.
        print((result.stdout + result.stderr)[-3000:], file=sys.stderr)
        raise RuntimeError(f"{Path(command[0]).name} {command[1]} exited {result.returncode}")
    return result.stdout


def verify_mock_bindings(root):
    """Check the fixed inventory and aliases of the copied ABC AWS fixture."""
    resources = 0
    for path in root.rglob("*.tf"):
        text = path.read_text()
        check(not re.search(r'(?m)^\s*provider\s+"', text), "Unexpected real provider configuration")
        matches = re.findall(r'(?ms)^(?:resource|data) "aws_.*?\{\n(.*?)^}', text)
        check(len(matches) == len(re.findall(r'(?m)^(?:resource|data) "aws_', text)), "Unknown fixture layout")
        resources += len(matches)
        check(all(re.search(r"(?m)^\s*provider\s*=\s*aws\.sandbox\s*$", body) for body in matches),
              "Resource outside the sandbox alias")
    check(resources == 8, "Unexpected AWS resource and data inventory")
    check(not list(root.rglob("*.tf.json")) and not list(root.rglob("*.tftest.json")),
          "Unexpected JSON configuration in the AWS fixture")
    tests = sorted(root.rglob("*.tftest.hcl"))
    expected = {"topology-overrides.tftest.hcl", "topology-plan.tftest.hcl"}
    check(len(tests) == 2 and {path.name for path in tests} == expected, "Unexpected AWS test inventory")
    for path in tests:
        text = path.read_text()
        check(text.count("providers = { aws.sandbox = aws.sandbox }") == 1 and
              text.count('mock_provider "aws"') == 1 and
              re.search(r'(?m)^\s*alias\s*=\s*"sandbox"\s*$', text) and
              not re.search(r'(?m)^\s*provider\s+"', text), "Missing sandbox provider mock")


def run(terraform, scratch, results, provider_dir):
    env = environment(scratch)

    def tf(directory, *arguments):
        return invoke([terraform, *arguments], directory, env)

    actual = json.loads(tf(scratch, "version", "-json"))["terraform_version"]
    check(actual == TERRAFORM_VERSION, f"Expected Terraform {TERRAFORM_VERSION}, got {actual}")

    aws = scratch / "aws"
    shutil.copytree(FIXTURES / "aws", aws)
    verify_mock_bindings(aws)
    mirror = ["-plugin-dir=" + str(provider_dir)] if provider_dir else []
    tf(aws, "init", "-backend=false", "-input=false", "-lockfile=readonly", *mirror)
    providers = set(re.findall(r"provider\[([^\]]+)\]", tf(aws, "providers", "-no-color")))
    check(providers == {AWS_PROVIDER}, "Unexpected Terraform provider inventory")
    for label in ("aws-plan", "aws-overrides"):
        suite, _ = SUITES[label]
        tf(aws, "test", "-no-color", "-filter=" + suite, f"-junit-xml={results / (label + '.xml')}")

    negative = scratch / "cross-variable"
    shutil.copytree(FIXTURES / "cross-variable", negative)
    tf(negative, "init", "-backend=false", "-input=false")
    tf(negative, "test", "-no-color", f"-junit-xml={results / 'cross-variable.xml'}")

    dynamic = FIXTURES / "dynamic" / "replay.py"
    invoke([sys.executable, "-B", str(dynamic), "--terraform", terraform, "--junit-dir", str(results)], scratch, env)

    check({path.name for path in results.glob("*.xml")} == set(JUNIT_FILES), "Unexpected JUnit file inventory")
    return sum(validate(suite, results / filename) for filename, suite in JUNIT_FILES.items())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("junit_dir", type=Path, help="Directory for the seven validated XML files")
    parser.add_argument("--terraform", default="terraform", help="Terraform 1.17.3 CLI executable")
    parser.add_argument("--provider-dir", type=Path, help="Optional local Terraform provider mirror")
    options = parser.parse_args()
    terraform = shutil.which(options.terraform)
    check(terraform is not None, "Terraform executable was not found")
    terraform = str(Path(terraform).resolve())
    provider_dir = options.provider_dir.resolve() if options.provider_dir else None
    if provider_dir:
        check(provider_dir.is_dir(), "Provider mirror must be a directory")
    output = options.junit_dir.resolve()
    output.mkdir(parents=True, exist_ok=True)
    check(not list(output.iterdir()), "Use an empty JUnit directory")

    with tempfile.TemporaryDirectory(prefix="terraform-modern-") as temporary:
        scratch = Path(temporary)
        results = scratch / "junit"
        results.mkdir()
        total = run(terraform, scratch, results, provider_dir)
        check(total == 9, "Unexpected mandatory case count")
        for filename in JUNIT_FILES:
            shutil.copyfile(results / filename, output / filename)

    print(f"Terraform {TERRAFORM_VERSION} · {len(JUNIT_FILES)} JUnit reports · {total} mandatory cases")


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, ValueError, OSError, subprocess.TimeoutExpired) as error:
        sys.exit(f"FAIL: {error}")
