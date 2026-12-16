"""Read storefront dimensions in the building's local frame."""
from math import isfinite
from pathlib import Path

import yaml

AREA = Path(__file__).resolve().parents[2] / "campus" / "生活区"
FIELDS = ("入口中心", "门框宽度", "通行宽度")


def read_shop(path, shop_width):
    node = yaml.compose(path.read_text(encoding="utf-8"), Loader=yaml.SafeLoader)
    if not isinstance(node, yaml.MappingNode) or len(node.value) != len(FIELDS):
        raise ValueError(f"{path.name} 请各填写一次 {'、'.join(FIELDS)}")
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if set(data) != set(FIELDS):
        raise ValueError(f"{path.name} 字段不匹配，应为 {'、'.join(FIELDS)}")
    for key, value in data.items():
        if type(value) not in (int, float) or not isfinite(value):
            raise ValueError(f"{path.name} 的{key}须为有限数值（米）")
    x, width, clear = (data[key] for key in FIELDS)
    if not 0 < clear < width:
        raise ValueError(f"{path.name} 通行宽度必须大于零且小于门框宽度")
    # Leave room for the fixed window pier and side wall in shops.front.
    left = -3.32 + .914 if path.stem == "红旗连锁" else -4.931 + .874
    right = shop_width / 2 - .29 - (.259 if path.stem == "红旗连锁" else .22)
    if not left < x - width / 2 < x + width / 2 < right:
        raise ValueError(f"{path.name} 门框超出可用立面，检查入口中心与门框宽度")
    return data


def load_shops(shop_width):
    return {name: read_shop(AREA / f"{name}.yaml", shop_width)
            for name in ("红旗连锁", "舞东风")}
