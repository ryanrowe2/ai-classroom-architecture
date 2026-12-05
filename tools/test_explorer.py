#!/usr/bin/env python3
"""Portable tests for the retrospective explorer generator, not historical app QA."""
import base64
import json
import re
import unittest
from build_explorer import ROOT, load, render, payload


class ExplorerTests(unittest.TestCase):
    def test_exact_embedded_data(self):
        body = render()
        embedded = re.search(r'<script id="source" type="application/json">(.*?)</script>', body, re.S).group(1)
        self.assertEqual(json.loads(embedded), load())

    def test_inventory(self):
        data = load()
        self.assertEqual(len(data['requirements']), 18)
        self.assertEqual(len(data['scenarios']), 18)
        self.assertEqual(sum(len(s['assertions']) for s in data['scenarios']), 51)
        self.assertEqual(len(data['risks']), 4)
        self.assertEqual(len(data['edges']), 8)

    def test_embedded_overview_bytes(self):
        self.assertEqual(base64.b64decode(load()['overview']), (ROOT / 'diagrams/system-overview.svg').read_bytes())

    def test_script_escaping(self):
        value = {'x': '</script><img src=x onerror=alert(1)>&\u2028'}
        encoded = payload(value)
        self.assertNotIn('<', encoded)
        self.assertNotIn('>', encoded)
        self.assertNotIn('&', encoded)
        self.assertEqual(json.loads(encoded), value)

    def test_deterministic(self):
        self.assertEqual(render(), render())

    def test_classroom_walkthrough(self):
        body = render()
        for phrase in ('Calculus I', 'Why is the derivative of a constant zero?',
                       'Differentiate x²', 'Differentiate 2x', 'Differentiate 3x + 1',
                       'Illustrative classroom interaction', 'Engineering leadership',
                       'Related requirements', 'Expected outcome', 'Original engineering plan'):
            self.assertIn(phrase, body)
        self.assertIn('Review the exponent', body)
        self.assertIn('Continue to exercise 3', body)

    def test_network_policy(self):
        body = render()
        self.assertIn("connect-src 'none'", body)
        self.assertNotRegex(body, r'<(?:script|link)\b[^>]*(?:src|href)=["\x27]https?://')
        self.assertNotIn('innerHTML', body)
        self.assertNotIn('eval(', body)


if __name__ == '__main__':
    unittest.main(verbosity=2)
