"""
Generate JSON data files for the Standard Infant Formula Market dashboard.
Produces:
  - public/data/value.json   (USD Million)
  - public/data/volume.json  (Million Units)
  - public/data/segmentation_analysis.json

Top-level segment types:
  By Product Type           -> 3-level (product type -> system -> item)
  By Ingredient Category    -> flat
  By Formulation Role       -> flat
  By Distribution Channel   -> flat
"""

import json
import os
import random

BASE = os.path.dirname(os.path.abspath(__file__))
VALUE_JSON = os.path.join(BASE, "public", "data", "value.json")
VOLUME_JSON = os.path.join(BASE, "public", "data", "volume.json")
SEG_JSON = os.path.join(BASE, "public", "data", "segmentation_analysis.json")

YEARS = [str(y) for y in range(2020, 2037)]

GEO_HIERARCHY = {
    "North America": ["U.S.", "Canada"],
    "Europe": [
        "Germany", "France", "UK", "Italy", "Spain",
        "Rest of Western Europe", "Eastern Europe",
    ],
    "Asia Pacific": [
        "China", "Vietnam", "Singapore", "Japan", "South Korea",
        "Thailand", "Indonesia", "Malaysia", "India", "Pakistan",
        "Rest of Asia Pacific",
    ],
    "Latin America": ["Brazil", "Mexico", "Rest of Latin America"],
}
REGIONS = list(GEO_HIERARCHY.keys())
ALL_COUNTRIES = [c for cs in GEO_HIERARCHY.values() for c in cs]

COUNTRY_VALUE_2026 = {
    "U.S.": 5400, "Canada": 620,
    "Germany": 980, "France": 870, "UK": 760, "Italy": 540, "Spain": 410,
    "Rest of Western Europe": 690, "Eastern Europe": 880,
    "China": 9200, "Vietnam": 520, "Singapore": 140, "Japan": 1850,
    "South Korea": 690, "Thailand": 430, "Indonesia": 1280,
    "Malaysia": 360, "India": 2150, "Pakistan": 540,
    "Rest of Asia Pacific": 720,
    "Brazil": 880, "Mexico": 640, "Rest of Latin America": 510,
}
COUNTRY_CAGR = {
    "U.S.": 0.052, "Canada": 0.048,
    "Germany": 0.045, "France": 0.044, "UK": 0.046, "Italy": 0.041,
    "Spain": 0.043, "Rest of Western Europe": 0.044, "Eastern Europe": 0.057,
    "China": 0.071, "Vietnam": 0.082, "Singapore": 0.062, "Japan": 0.034,
    "South Korea": 0.052, "Thailand": 0.066, "Indonesia": 0.078,
    "Malaysia": 0.069, "India": 0.094, "Pakistan": 0.087,
    "Rest of Asia Pacific": 0.063,
    "Brazil": 0.058, "Mexico": 0.061, "Rest of Latin America": 0.055,
}

# ----- Hierarchical: By Product Type -> System -> Items -----
# System-level names must be unique per product type, so each system label
# is suffixed with its product-type short tag.
PRODUCT_TYPE_TREE = {
    "Premature / Preterm Formula": {
        "By Protein System (Premature)": {
            "weight": 0.30,
            "items": [
                "Structured protein blends",
                "High-digestibility protein systems",
                "Protein fortification systems",
                "Specialised whey-based protein systems",
            ],
        },
        "By Lipid System (Premature)": {
            "weight": 0.25,
            "items": [
                "DHA-fortified systems",
                "DHA + ARA systems",
                "MCT-containing lipid systems",
                "OPO / structured lipid systems",
                "Energy-dense lipid blends",
            ],
        },
        "By Functional Ingredient Enrichment (Premature)": {
            "weight": 0.25,
            "items": [
                "Formula ingredients with probiotics",
                "Formula ingredients with postbiotics",
                "Formula ingredients with synbiotics",
                "Formula ingredients with HMOs",
                "Formula ingredients with prebiotics",
                "Formula ingredients with combined functional enrichment",
            ],
        },
        "By Micronutrient System (Premature)": {
            "weight": 0.20,
            "items": [
                "Vitamin-enriched blends",
                "Mineral-enriched blends",
                "Bone-support micronutrient systems",
                "Trace element premixes",
            ],
        },
    },
    "Hypoallergenic / Allergy Formula": {
        "By Protein System (Hypoallergenic)": {
            "weight": 0.35,
            "items": [
                "Extensively hydrolysed whey protein",
                "Extensively hydrolysed casein protein",
                "Amino acid-based blends",
                "Elemental protein systems",
                "Human milk protein analogue systems",
            ],
        },
        "By Lipid System (Hypoallergenic)": {
            "weight": 0.22,
            "items": [
                "DHA-fortified systems",
                "DHA + ARA systems",
                "Algal DHA systems",
                "Fungal ARA systems",
                "Tolerance-focused lipid blends",
            ],
        },
        "By Functional Ingredient Enrichment (Hypoallergenic)": {
            "weight": 0.23,
            "items": [
                "Formula ingredients with probiotics",
                "Formula ingredients with postbiotics",
                "Formula ingredients with synbiotics",
                "Formula ingredients with HMOs",
                "Formula ingredients with prebiotics",
                "Formula ingredients with combined immune-support enrichment",
            ],
        },
        "By Carbohydrate System (Hypoallergenic)": {
            "weight": 0.20,
            "items": [
                "Lactose-free carbohydrate systems",
                "Reduced-lactose systems",
                "Alternative carbohydrate systems",
            ],
        },
    },
    "Metabolic Disorder Formula": {
        "By Protein / Nitrogen System (Metabolic)": {
            "weight": 0.35,
            "items": [
                "Amino acid-defined blends",
                "Disorder-specific amino acid exclusion blends",
                "Nitrogen-balanced metabolic systems",
                "Human milk protein analogue systems",
            ],
        },
        "By Lipid System (Metabolic)": {
            "weight": 0.22,
            "items": [
                "Essential fatty acid blends",
                "DHA-containing systems",
                "DHA + ARA systems",
                "Structured fat systems",
            ],
        },
        "By Functional Ingredient Enrichment (Metabolic)": {
            "weight": 0.20,
            "items": [
                "Formula ingredients with probiotics",
                "Formula ingredients with postbiotics",
                "Formula ingredients with synbiotics",
                "Formula ingredients with HMOs",
                "Formula ingredients with prebiotics",
            ],
        },
        "By Micronutrient System (Metabolic)": {
            "weight": 0.23,
            "items": [
                "Disorder-specific vitamin blends",
                "Disorder-specific mineral blends",
                "Clinical metabolic micronutrient systems",
                "Trace nutrient premixes",
            ],
        },
    },
    "GI Comfort / Anti-Reflux Formula": {
        "By Protein System (GI Comfort)": {
            "weight": 0.30,
            "items": [
                "Partially hydrolysed protein systems",
                "Extensively hydrolysed protein systems",
                "Easy-digest protein blends",
                "GI tolerance-focused protein systems",
            ],
        },
        "By Lipid System (GI Comfort)": {
            "weight": 0.25,
            "items": [
                "DHA-fortified systems",
                "DHA + ARA systems",
                "MCT-containing lipid systems",
                "OPO / structured lipid blends",
                "Digestibility-focused fat systems",
            ],
        },
        "By Functional Ingredient Enrichment (GI Comfort)": {
            "weight": 0.23,
            "items": [
                "Formula ingredients with probiotics",
                "Formula ingredients with postbiotics",
                "Formula ingredients with synbiotics",
                "Formula ingredients with HMOs",
                "Formula ingredients with prebiotics",
                "Combined digestive-health enrichment systems",
            ],
        },
        "By Thickening / Carbohydrate System (GI Comfort)": {
            "weight": 0.22,
            "items": [
                "Starch-based thickening systems",
                "Rice starch-based systems",
                "Gum-based thickening systems",
                "Alternative carbohydrate support systems",
            ],
        },
    },
    "Post-Discharge / Transitional Formula": {
        "By Protein System (Post-Discharge)": {
            "weight": 0.30,
            "items": [
                "Transitional whey protein systems",
                "Catch-up growth protein systems",
                "High-digestibility protein systems",
                "Structured protein blends",
            ],
        },
        "By Lipid System (Post-Discharge)": {
            "weight": 0.25,
            "items": [
                "DHA-fortified systems",
                "DHA + ARA systems",
                "MCT-containing systems",
                "Structured growth-support lipid systems",
            ],
        },
        "By Functional Ingredient Enrichment (Post-Discharge)": {
            "weight": 0.23,
            "items": [
                "Formula ingredients with probiotics",
                "Formula ingredients with postbiotics",
                "Formula ingredients with synbiotics",
                "Formula ingredients with HMOs",
                "Formula ingredients with prebiotics",
                "Combined recovery-support enrichment systems",
            ],
        },
        "By Micronutrient System (Post-Discharge)": {
            "weight": 0.22,
            "items": [
                "Growth-support vitamin blends",
                "Mineral fortification blends",
                "Bone and immune support systems",
                "Transitional micronutrient premixes",
            ],
        },
    },
    "Lactose-Free Specialized Formula": {
        "By Protein System (Lactose-Free)": {
            "weight": 0.30,
            "items": [
                "Intact protein lactose-free systems",
                "Hydrolysed protein lactose-free systems",
                "Amino acid-based lactose-free systems",
            ],
        },
        "By Lipid System (Lactose-Free)": {
            "weight": 0.23,
            "items": [
                "DHA-fortified systems",
                "DHA + ARA systems",
                "Algal DHA systems",
                "Digestibility-focused lipid blends",
            ],
        },
        "By Functional Ingredient Enrichment (Lactose-Free)": {
            "weight": 0.22,
            "items": [
                "Formula ingredients with probiotics",
                "Formula ingredients with postbiotics",
                "Formula ingredients with synbiotics",
                "Formula ingredients with HMOs",
                "Formula ingredients with prebiotics",
            ],
        },
        "By Carbohydrate Replacement System (Lactose-Free)": {
            "weight": 0.25,
            "items": [
                "Glucose polymer-based systems",
                "Maltodextrin-based systems",
                "Sucrose-containing systems",
                "Other lactose-replacement carbohydrate systems",
            ],
        },
    },
}

# Top-level Product Type proportions (sum = 1.0)
PRODUCT_TYPE_PROPS = {
    "Premature / Preterm Formula": 0.18,
    "Hypoallergenic / Allergy Formula": 0.22,
    "Metabolic Disorder Formula": 0.10,
    "GI Comfort / Anti-Reflux Formula": 0.20,
    "Post-Discharge / Transitional Formula": 0.15,
    "Lactose-Free Specialized Formula": 0.15,
}

# ----- Flat segment types -----
FLAT_SEGMENTS = {
    "By Ingredient Category": [
        "Probiotics, Postbiotics, and Synbiotics",
        "Human Milk Oligosaccharides (HMOs)",
        "Lipids",
        "Specialised Proteins",
        "Prebiotics",
        "Functional Lipids",
        "Clinical-Grade Vitamins, Minerals, and Micronutrients",
    ],
    "By Formulation Role": [
        "Growth and Development Support",
        "Digestive Health and GI Tolerance Support",
        "Anti-Reflux Support",
        "Allergy and Immune Support",
        "Microbiome Support",
        "Fat Absorption and Energy Support",
        "Cognitive and Visual Development Support",
        "Bone and Micronutrient Support",
        "Metabolic Nutrition Support",
        "Post-Discharge and Recovery Support",
        "Lactose-Free Nutrition Support",
        "Multi-Functional Clinical Support",
    ],
    "By Distribution Channel": [
        "Hospital Procurement",
        "Clinic / Specialist Prescription",
        "Retail Pharmacy",
        "E-Commerce / Online Pharmacy",
        "Direct-to-Patient Channel",
    ],
}


def make_props(items, seed):
    rng = random.Random(seed)
    raw = [rng.uniform(0.6, 1.4) for _ in items]
    s = sum(raw)
    return [r / s for r in raw]


FLAT_PROPS = {st: make_props(items, hash(st) & 0xFFFFFFFF) for st, items in FLAT_SEGMENTS.items()}

# Per-system leaf proportions, normalized within each system
SYSTEM_LEAF_PROPS = {}
for pt, systems in PRODUCT_TYPE_TREE.items():
    SYSTEM_LEAF_PROPS[pt] = {}
    for sys_name, sys_def in systems.items():
        SYSTEM_LEAF_PROPS[pt][sys_name] = make_props(
            sys_def["items"], hash(pt + sys_name) & 0xFFFFFFFF
        )


def project_series(value_2026, cagr):
    base_idx = YEARS.index("2026")
    return {
        y: round(value_2026 * ((1 + cagr) ** (i - base_idx)), 2)
        for i, y in enumerate(YEARS)
    }


def scale_series(series, factor, decimals=1):
    return {y: round(v * factor, decimals) for y, v in series.items()}


def with_aggregated(series, children):
    """Return a node mixing year totals (with _aggregated flag) and child nodes."""
    node = dict(series)
    node["_aggregated"] = True
    node.update(children)
    return node


def build_geo_segments(value_2026, cagr, decimals=1):
    """Return nested {segment_type: ...} block for one geography."""
    total = project_series(value_2026, cagr)
    out = {}

    # By Product Type (3-level, with parent aggregations)
    pt_block = {}
    for pt, sys_dict in PRODUCT_TYPE_TREE.items():
        pt_total = scale_series(total, PRODUCT_TYPE_PROPS[pt], decimals)
        sys_children = {}
        for sys_name, sys_def in sys_dict.items():
            sys_total = scale_series(pt_total, sys_def["weight"], decimals)
            leaves = {}
            for item, p in zip(sys_def["items"], SYSTEM_LEAF_PROPS[pt][sys_name]):
                leaves[item] = scale_series(sys_total, p, decimals)
            sys_children[sys_name] = with_aggregated(sys_total, leaves)
        pt_block[pt] = with_aggregated(pt_total, sys_children)
    out["By Product Type"] = pt_block

    # Flat segments (no aggregation needed - leaves are level 1)
    for seg_type, items in FLAT_SEGMENTS.items():
        node = {}
        for item, p in zip(items, FLAT_PROPS[seg_type]):
            node[item] = scale_series(total, p, decimals)
        out[seg_type] = node

    return out


def aggregate_segments(country_blocks):
    """Sum nested segment blocks across a list of country blocks."""
    def add(a, b):
        if isinstance(a, dict) and isinstance(b, dict):
            out = {}
            for k in a:
                if k == "_aggregated":
                    out[k] = True
                    continue
                out[k] = add(a[k], b[k])
            return out
        if isinstance(a, bool) or isinstance(b, bool):
            return True
        return round(a + b, 2)

    result = country_blocks[0]
    for blk in country_blocks[1:]:
        result = add(result, blk)
    return result


def build_data(is_volume=False):
    data = {}
    decimals = 2 if is_volume else 1
    for country in ALL_COUNTRIES:
        v2026 = COUNTRY_VALUE_2026[country]
        if is_volume:
            v2026 = v2026 / 22.0
        data[country] = build_geo_segments(v2026, COUNTRY_CAGR[country], decimals)

    # Aggregate to regions
    for region, countries in GEO_HIERARCHY.items():
        region_block = aggregate_segments([data[c] for c in countries])
        # Add "By Country" sub-listing
        by_country = {}
        for c in countries:
            year_totals = {y: 0.0 for y in YEARS}
            for pt_node in data[c]["By Product Type"].values():
                for y in YEARS:
                    year_totals[y] += pt_node[y]
            by_country[c] = {y: round(year_totals[y], decimals) for y in YEARS}
        region_block["By Country"] = by_country
        data[region] = region_block
    return data


def build_segmentation_analysis():
    analysis = {"Global": {}}

    # By Product Type (3-level)
    pt_node = {}
    for pt, sys_dict in PRODUCT_TYPE_TREE.items():
        sys_node = {}
        for sys_name, sys_def in sys_dict.items():
            sys_node[sys_name] = {item: {} for item in sys_def["items"]}
        pt_node[pt] = sys_node
    analysis["Global"]["By Product Type"] = pt_node

    # Flat segments
    for seg_type, items in FLAT_SEGMENTS.items():
        analysis["Global"][seg_type] = {item: {} for item in items}

    # By Region geography hierarchy
    analysis["Global"]["By Region"] = {}
    for region, countries in GEO_HIERARCHY.items():
        analysis["Global"]["By Region"][region] = {c: {} for c in countries}

    return analysis


def main():
    print("Generating value data...")
    value_data = build_data(is_volume=False)
    print("Generating volume data...")
    volume_data = build_data(is_volume=True)
    seg_analysis = build_segmentation_analysis()

    os.makedirs(os.path.dirname(VALUE_JSON), exist_ok=True)
    with open(VALUE_JSON, "w", encoding="utf-8") as f:
        json.dump(value_data, f, indent=2)
    with open(VOLUME_JSON, "w", encoding="utf-8") as f:
        json.dump(volume_data, f, indent=2)
    with open(SEG_JSON, "w", encoding="utf-8") as f:
        json.dump(seg_analysis, f, indent=2)

    print(f"Wrote {VALUE_JSON}")
    print(f"Wrote {VOLUME_JSON}")
    print(f"Wrote {SEG_JSON}")
    print(f"Top-level segment types: {list(value_data['North America'].keys())}")


if __name__ == "__main__":
    main()
