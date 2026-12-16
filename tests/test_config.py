import math
from pathlib import Path
import sys
import tempfile
import unittest

import yaml

MODEL = Path(__file__).resolve().parents[1] / "七高校园模型" / "建模源文件"
sys.path.insert(0, str(MODEL))
from campus_config import load_shops, read_shop


class StoreTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.store = Path(directory.name) / "舞东风.yaml"
        self.fields = {"入口中心": 4.0, "门框宽度": 3.0, "通行宽度": 1.2}

    def test_live_parameters(self):
        from residences import SHOPW
        from shops import RDOOR, WDOOR, wupath
        shops = load_shops(SHOPW)
        self.assertEqual(RDOOR, shops["红旗连锁"]["入口中心"])
        self.assertEqual(WDOOR, shops["舞东风"]["入口中心"])
        self.assertEqual(wupath()[-1][0], WDOOR)

    def test_valid_edit(self):
        self.store.write_text(yaml.safe_dump(self.fields), encoding="utf8")
        self.assertEqual(read_shop(self.store, 22.46), self.fields)

    def test_invalid_dimensions(self):
        for key, value in [("入口中心", 20), ("入口中心", math.nan), ("通行宽度", 0),
                           ("门框宽度", 1), ("入口中心", True), ("未知参数", 1)]:
            with self.subTest(key=key, value=value):
                self.store.write_text(yaml.safe_dump({**self.fields, key: value}), encoding="utf8")
                with self.assertRaises(ValueError):
                    read_shop(self.store, 22.46)

    def test_duplicate(self):
        self.store.write_text(yaml.safe_dump(self.fields) + "入口中心: 3\n", encoding="utf8")
        with self.assertRaises(ValueError):
            read_shop(self.store, 22.46)
