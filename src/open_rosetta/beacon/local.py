# SPDX-License-Identifier: MPL-2.0
"""Explicitly authorized local assessment; no server, model, secret or network."""
import argparse
import json
from .demo import demonstrate

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--consent', action='store_true', help='Authorize this synthetic local assessment')
    parser.add_argument('--scenario', choices=('current','revoked','unknown'), required=True)
    args = parser.parse_args()
    if not args.consent:
        parser.error('Explicit --consent is required; no assessment performed')
    print(json.dumps(demonstrate(args.scenario), sort_keys=True))

if __name__ == '__main__':
    main()
