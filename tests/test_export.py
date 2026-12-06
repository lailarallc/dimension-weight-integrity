"""Tests for the JSON export script — encoding and hero.json schema."""

import json
import pathlib

import pytest

from scripts.export_frontend_json import DecimalEncoder

import decimal


def test_decimal_encoder_converts_to_float():
    data = {"value": decimal.Decimal("21.50")}
    result = json.loads(json.dumps(data, cls=DecimalEncoder))
    assert result["value"] == 21.5
    assert isinstance(result["value"], float)


def test_hero_json_schema_keys():
    """Verify expected top-level keys in the hero JSON output."""
    hero_path = pathlib.Path(__file__).parent.parent / "frontend" / "src" / "data" / "hero.json"
    hero = json.loads(hero_path.read_text())
    expected_keys = {"hero_sku", "cost", "paradox"}
    assert set(hero.keys()) == expected_keys


ALL_SKUS_PATH = pathlib.Path(__file__).parent.parent / "frontend" / "src" / "data" / "all_skus.json"

# The 18 valid NMFC classes. Membership only — the threshold mapping is
# drift-guarded in test_cost_math.py.
VALID_NMFC_CLASSES = {
    50, 55, 60, 65, 70, 77.5, 85, 92.5, 100, 110,
    125, 150, 175, 200, 250, 300, 400, 500,
}


@pytest.fixture
def all_skus():
    return json.loads(ALL_SKUS_PATH.read_text())


def test_all_skus_aggregate_reconciles_to_sku_totals(all_skus):
    total = sum(s["cost"]["total_annual_cost"] for s in all_skus["skus"])
    assert round(total, 2) == round(all_skus["aggregate"]["total_annual_cost"], 2)
    assert all_skus["aggregate"]["total_skus"] == len(all_skus["skus"])


def test_all_skus_row_totals_equal_sum_of_their_drivers(all_skus):
    for s in all_skus["skus"]:
        drivers = sum(d["annual_cost"] for d in s["cost"]["drivers"].values())
        assert round(drivers, 2) == round(s["cost"]["total_annual_cost"], 2), s["sku"]


def test_all_skus_driver_math_holds(all_skus):
    for s in all_skus["skus"]:
        for name, d in s["cost"]["drivers"].items():
            expected = round(d["per_unit_delta"] * d["annual_units"], 2)
            assert d["annual_cost"] == expected, f"{s['sku']}/{name}"


def test_no_sku_silently_fell_through_to_the_class_500_fallback(all_skus):
    """A zero or null cube yields a null density, which the dbt macro's CASE
    sends to the class-500 fallback — the most expensive class — with no error.
    Every shipped SKU must have a real positive density, so that fallback is
    never the reason a SKU is priced."""
    for s in all_skus["skus"]:
        density = s["density_lb_per_ft3"]
        assert density is not None and density > 0, f"{s['sku']} has no usable density"
        assert s["freight_class"] in VALID_NMFC_CLASSES, s["sku"]


def test_no_negative_costs_anywhere(all_skus):
    for s in all_skus["skus"]:
        assert s["cost"]["total_annual_cost"] >= 0, s["sku"]
        for name, d in s["cost"]["drivers"].items():
            assert d["annual_cost"] >= 0, f"{s['sku']}/{name}"


def test_hero_json_annual_cost_formula():
    """annual_cost = per_unit_delta × annual_units for each cost driver."""
    hero_path = pathlib.Path(__file__).parent.parent / "frontend" / "src" / "data" / "hero.json"
    hero = json.loads(hero_path.read_text())
    for name, driver in hero["cost"].items():
        expected = round(driver["per_unit_delta"] * driver["annual_units"], 2)
        assert driver["annual_cost"] == expected, f"{name}: {driver['annual_cost']} != {expected}"


# --- four_system.json: every SKU in all four systems, and the two counts ---

from scripts.export_frontend_json import RETAIL_FIELDS, build_four_system_json

FOUR_SYSTEM_PATH = pathlib.Path(__file__).parent.parent / "frontend" / "src" / "data" / "four_system.json"
TOL = {"weight_lb": 0.5, "dimension_in": 0.5}
WMS = {"case_gross_weight_lb": "20.00", "case_length_in": "10", "case_width_in": "8", "case_height_in": "6"}


def mart_rows(sku, erp, gdsn, wms=WMS):
    """fct_attribute_divergence rows for one SKU: mor_value is the WMS value."""
    D = decimal.Decimal
    rows = []
    for system, values in (("erp", erp), ("gdsn", gdsn)):
        for f in RETAIL_FIELDS:
            rows.append({"sku": sku, "system": system, "field": f,
                         "system_value": D(values[f]), "mor_value": D(wms[f])})
    rows.append({"sku": sku, "system": "shopify", "field": "ship_weight_lb",
                 "system_value": D("1.0"), "mor_value": D("2.05")})
    return rows


def test_a_difference_exactly_at_the_tolerance_does_not_count():
    """Strictly greater than, as fct_attribute_divergence.sql flags."""
    at_edge = dict(WMS, case_gross_weight_lb="20.50", case_width_in="8.5")
    out = build_four_system_json(mart_rows("A", erp=at_edge, gdsn=at_edge), TOL)
    assert out["counts"]["erp_differs_from_warehouse"] == 0
    assert out["counts"]["published_differs_from_erp"] == 0


def test_one_field_past_the_tolerance_is_enough():
    erp = dict(WMS, case_height_in="6.51")
    out = build_four_system_json(mart_rows("A", erp=erp, gdsn=WMS), TOL)
    assert out["counts"]["erp_differs_from_warehouse"] == 1
    assert out["counts"]["published_differs_from_erp"] == 1


def test_published_is_compared_to_erp_not_to_the_warehouse():
    """GDSN that copies a wrong ERP value matches ERP, though both miss WMS."""
    wrong = dict(WMS, case_gross_weight_lb="18.00")
    out = build_four_system_json(mart_rows("A", erp=wrong, gdsn=wrong), TOL)
    assert out["counts"] == {"published_differs_from_erp": 0,
                             "erp_differs_from_warehouse": 1, "total_skus": 1}


def test_skus_come_out_sorted_with_all_four_systems():
    rows = mart_rows("B", erp=WMS, gdsn=WMS) + mart_rows("A", erp=WMS, gdsn=WMS)
    out = build_four_system_json(rows, TOL)
    assert [s["sku"] for s in out["skus"]] == ["A", "B"]
    assert out["skus"][0]["shopify"] == {"ship_weight_lb": decimal.Decimal("1.0"),
                                         "dtc_parcel_gross_lb": decimal.Decimal("2.05")}
    assert out["skus"][0]["wms"]["case_gross_weight_lb"] == decimal.Decimal("20.00")


def test_a_system_missing_a_field_fails_loudly():
    rows = [r for r in mart_rows("A", erp=WMS, gdsn=WMS)
            if not (r["system"] == "gdsn" and r["field"] == "case_height_in")]
    with pytest.raises(ValueError, match="gdsn is missing"):
        build_four_system_json(rows, TOL)


@pytest.fixture
def four_system():
    return json.loads(FOUR_SYSTEM_PATH.read_text())


def test_shipped_counts_recompute_from_shipped_values(four_system):
    def differs(a, b):
        return any(abs(decimal.Decimal(str(a[f])) - decimal.Decimal(str(b[f]))) > decimal.Decimal("0.5")
                   for f in RETAIL_FIELDS)
    skus = four_system["skus"]
    assert four_system["counts"] == {
        "published_differs_from_erp": sum(differs(s["gdsn"], s["erp"]) for s in skus),
        "erp_differs_from_warehouse": sum(differs(s["erp"], s["wms"]) for s in skus),
        "total_skus": len(skus),
    }


def test_four_system_matches_the_hero_panel(four_system):
    """The one SKU the tool already shows in full must agree value for value."""
    hero_path = pathlib.Path(__file__).parent.parent / "frontend" / "src" / "data" / "hero.json"
    hero = json.loads(hero_path.read_text())["hero_sku"]
    row = next(s for s in four_system["skus"] if s["sku"] == hero["sku"])
    for system in hero["systems"]:
        for d in system["divergences"]:
            if system["system"] == "shopify":
                assert row["shopify"]["ship_weight_lb"] == d["system_value"]
                assert row["shopify"]["dtc_parcel_gross_lb"] == d["mor_value"]
            else:
                assert row[system["system"]][d["field"]] == d["system_value"], (system["system"], d["field"])
                assert row["wms"][d["field"]] == d["mor_value"]


def test_four_system_reproduces_every_published_divergence_count(four_system, all_skus):
    """all_skus.json's per-SKU divergence_count was flagged by the mart from the
    same values. Recomputing it from four_system.json for all 50 SKUs ties the
    new file to the shipped one (ERP, GDSN and web store values included)."""
    tol = decimal.Decimal("0.5")
    D = lambda v: decimal.Decimal(str(v))  # noqa: E731
    by_sku = {s["sku"]: s for s in four_system["skus"]}
    assert set(by_sku) == {s["sku"] for s in all_skus["skus"]}
    for s in all_skus["skus"]:
        row = by_sku[s["sku"]]
        n = sum(abs(D(row[sys][f]) - D(row["wms"][f])) > tol
                for sys in ("erp", "gdsn") for f in RETAIL_FIELDS)
        n += abs(D(row["shopify"]["ship_weight_lb"]) - D(row["shopify"]["dtc_parcel_gross_lb"])) > tol
        assert n == s["divergence_count"], s["sku"]
        assert row["wms"]["case_gross_weight_lb"] == s["case_gross_weight_lb"], s["sku"]
