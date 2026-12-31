import copy
import unittest

import check


class IndexTests(unittest.TestCase):
    def setUp(self):
        self.data = check.read()

    def test_clean_snapshot(self):
        check.validate(self.data)
        self.assertEqual(check.render(self.data), check.README.read_text(encoding="utf-8"))

    def test_drift_and_duplicates(self):
        for field, value in [('name', 'unscoped'), ('version', 'latest'),
                             ('repository', 'https://github.com/other/project'),
                             ('registry', 'https://pypi.org/project/other/'),
                             ('description', 'text | [link](https://example.com)')]:
            with self.subTest(field=field), self.assertRaises(ValueError):
                data = copy.deepcopy(self.data)
                data['packages'][0][field] = value
                check.validate(data)
        self.data['packages'].append(self.data['packages'][0])
        with self.assertRaises(ValueError):
            check.validate(self.data)

    def test_missing_or_extra_package_fails_snapshot_comparison(self):
        with self.assertRaises(ValueError):
            check.compare(self.data, {'packages': []})

    def test_rust_release_links(self):
        item = next(p for p in self.data["packages"] if p["ecosystem"] == "rust")
        self.assertIn(item["registry"] + "/" + item["version"], check.render(self.data))
        item["docs"] = item["docs"].replace("/rust/", "/")
        with self.assertRaises(ValueError):
            check.validate(self.data)

    def test_scoped_npm_identity(self):
        item = next(p for p in self.data['packages'] if p['ecosystem'] == 'npm')
        self.assertTrue(item['name'].startswith('@pqblocks/'))
        item['name'] = item['name'].split('/')[-1]
        with self.assertRaises(ValueError):
            check.validate(self.data)
