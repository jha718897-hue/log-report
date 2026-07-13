#!/bin/bash
set -uo pipefail

# pytest and pytest-json-ctrf are baked into the environment image
# (environment/Dockerfile), so nothing is installed at verify time.
# No `set -e`: a pytest failure must still result in reward 0 being written.

mkdir -p /logs/verifier

pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json
rc=$?

if [ "$rc" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
