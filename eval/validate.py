#!/usr/bin/env python3
"""Deterministic validity / health checker for the zettelkasten.

Spec: docs/spec/validity-script.md. Standard library only.
"""
from __future__ import annotations

import re
import sys
import statistics
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path


def parse_frontmatter(fm_text: str) -> dict:
    """Parse the YAML subset the spec uses: key: value, [a, b] lists, quotes."""
    fm: dict = {}
    for line in fm_text.splitlines():
        if not line.strip() or ':' not in line:
            continue
        key, _, val = line.partition(':')
        key = key.strip()
        val = val.strip()
        if val.startswith('[') and val.endswith(']'):
            inner = val[1:-1].strip()
            fm[key] = [x.strip().strip('"').strip("'") for x in inner.split(',') if x.strip()]
        else:
            fm[key] = val.strip('"').strip("'")
    return fm


def split_frontmatter(text: str):
    """Return (frontmatter_dict, body_text, body_start_lineno).

    body_start_lineno is the 1-indexed absolute line number of the first body line.
    """
    lines = text.splitlines()
    if lines and lines[0].strip() == '---':
        for i in range(1, len(lines)):
            if lines[i].strip() == '---':
                fm = parse_frontmatter('\n'.join(lines[1:i]))
                body = '\n'.join(lines[i + 1:])
                return fm, body, i + 2
    return {}, text, 1
