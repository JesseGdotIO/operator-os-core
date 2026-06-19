from pathlib import Path
import re


REQUIRED_FILES = [
    "README.md",
    "GETTING-STARTED.md",
    "USAGE.md",
    "SALES.md",
    "FULFILLMENT.md",
    "UPGRADE.md",
    "operator-os-core-v0.1.0.zip",
    "index.html",
]

REQUIRED_DIRS = [
    "prompts",
    "templates",
    "notion",
    "marketing",
]

# ----------------------------------------------------------------------
# Copy honesty and no-fabrication test gates (story-007)
#
# Enforces the strict "no-fabrication proof policy" across AGENTS.md,
# README.md, SALES.md, LAUNCH-ASSETS.md, PRODUCT-STANDARDS, IMPROVEMENT.md.
# "Real results get added only when real, named users report them."
# "Any 'X hours saved' number you see in an example is illustrative and labeled as such."
#
# - Scans only listed buyer/seller-facing docs (defensive .exists()).
# - Forbids clear result-metric promises and direct testimonial language
#   (case-insensitive, word boundaries). Allows ritual time estimates
#   like "30-minute" and "in ~30 minutes".
# - Requires honesty markers in main policy-carrying files.
# - Explicitly skips prompts/ and templates/ (worked examples there are
#   labeled "illustrative — not a real customer" and permitted).
# - Tests are additive; existing pack tests unchanged.
# - Gate remains `pytest -q`.
# ----------------------------------------------------------------------

def test_required_files_exist() -> None:
    root = Path(__file__).resolve().parents[1]
    for rel in REQUIRED_FILES:
        assert (root / rel).is_file(), f"missing file: {rel}"


def test_required_directories_exist() -> None:
    root = Path(__file__).resolve().parents[1]
    for rel in REQUIRED_DIRS:
        assert (root / rel).is_dir(), f"missing directory: {rel}"


def test_readme_keeps_operator_os_positioning() -> None:
    root = Path(__file__).resolve().parents[1]
    readme = (root / "README.md").read_text(encoding="utf-8", errors="replace")
    assert "30-Minute Revenue Week" in readme
    assert "Revenue Solopreneur Core" in readme


def test_fulfillment_doc_exists_and_complete() -> None:
    root = Path(__file__).resolve().parents[1]
    ful = (root / "FULFILLMENT.md").read_text(encoding="utf-8", errors="replace")
    assert "What you receive" in ful
    assert "verify" in ful.lower()
    assert "instant" in ful.lower()


def test_getting_started_references_fulfillment() -> None:
    root = Path(__file__).resolve().parents[1]
    gs = (root / "GETTING-STARTED.md").read_text(encoding="utf-8", errors="replace")
    assert "FULFILLMENT.md" in gs
    assert "in your download" in gs.lower() or "included in your download" in gs.lower()


def test_upgrade_doc_exists_and_plan() -> None:
    root = Path(__file__).resolve().parents[1]
    assert "UPGRADE.md" in REQUIRED_FILES
    upg = (root / "UPGRADE.md").read_text(encoding="utf-8", errors="replace")
    assert "v1.1" in upg or "upgrade" in upg.lower()
    assert "Core" in upg
    assert "entitlement" in upg.lower() or "recurring" in upg.lower()


def test_index_has_buy_cta():
    """Guard: index.html CTA must point to exact Plant product URL with expected text (hermetic, no network)."""
    root = Path(__file__).resolve().parents[1]
    html = (root / "index.html").read_text(encoding="utf-8", errors="replace")
    assert "hermesplant.com/products/operator-os-core" in html
    assert "Get Operator OS Core on Hermes Plant" in html
    # CTA anchor is stable via id or class
    assert 'id="buy-cta"' in html or 'class="cta"' in html


def test_readme_buy_url_if_present():
    """If README references the Plant product URL, it must be the exact expected one (no wrong/malformed links)."""
    root = Path(__file__).resolve().parents[1]
    readme = (root / "README.md").read_text(encoding="utf-8", errors="replace")
    if "hermesplant.com" in readme:
        assert "https://hermesplant.com/products/operator-os-core" in readme


# ----------------------------------------------------------------------
# story-007: no-fabrication and key-phrase regression guards
# ----------------------------------------------------------------------

SCAN_FILES = [
    "SALES.md",
    "marketing/landing-copy.md",
    "README.md",
    "GETTING-STARTED.md",
    "USAGE.md",
    "LAUNCH-ASSETS.md",
    "index.html",
    "FULFILLMENT.md",
    "UPGRADE.md",
]

FORBIDDEN_PATTERNS = [
    re.compile(r"\b(saved?|save)\s+\d+\s*(hours?|hrs?|minutes?|min)\b", re.IGNORECASE),
    re.compile(r"\b\d+%\s*(more|increase|growth|revenue|conversion)\b", re.IGNORECASE),
    re.compile(r"\btestimonials?\b", re.IGNORECASE),
    re.compile(r"\breal (customer|buyer|user)s? (report|said|achieved)\b", re.IGNORECASE),
]

HONESTY_MARKERS = [
    "zero fabricated",
    "illustrative — not a real customer",
    "no fabricated testimonials or metrics",
    "Proof policy",
]

KEY_PHRASES = {
    "FULFILLMENT.md": ["What you receive"],
    "UPGRADE.md": ["v1.1", "upgrade"],
    "README.md": ["30-Minute Revenue Week", "Revenue Solopreneur Core"],
    "index.html": ["upgrade path note"],
    "SALES.md": ["Upgrade path"],
    "GETTING-STARTED.md": ["FULFILLMENT.md"],
}


def _get_context(text: str, start: int, end: int, pad: int = 120) -> str:
    cstart = max(0, start - pad)
    cend = min(len(text), end + pad)
    return text[cstart:cend]


def _is_allowed_context(context: str) -> bool:
    c = context.lower()
    return (
        "illustrative" in c
        or "no fabricated" in c
        or "zero fabricated" in c
        or "proof policy" in c
        or "fabricated" in c
        or "invented" in c
        or "not padded" in c
    )


def test_no_fabricated_metrics_or_testimonials() -> None:
    """Scan key copy files for forbidden fabricated claims.
    Would catch e.g. "saved 5 hours", "10% more revenue", bare "testimonials",
    or "real users report" outside explicit honesty/illustrative context.
    Skips non-listed dirs; defensive on existence.
    """
    root = Path(__file__).resolve().parents[1]
    for rel in SCAN_FILES:
        p = root / rel
        if not p.exists():
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        for pat in FORBIDDEN_PATTERNS:
            for m in pat.finditer(text):
                ctx = _get_context(text, m.start(), m.end())
                if not _is_allowed_context(ctx):
                    assert False, (
                        f"Forbidden pattern match in {rel}: {pat.pattern!r} "
                        f"near: {ctx!r}. Violates no-fabrication policy."
                    )


def test_key_buyer_phrases_present() -> None:
    """Regression guard referencing files updated by stories 002-005.
    Ensures key buyer-facing phrases from fulfillment, upgrade path,
    positioning, and CTA language remain present after future copy edits.
    """
    root = Path(__file__).resolve().parents[1]
    for rel, phrases in KEY_PHRASES.items():
        p = root / rel
        if not p.exists():
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        text_lower = text.lower()
        for phrase in phrases:
            if phrase.lower() in ("v1.1", "upgrade"):
                assert phrase.lower() in text_lower or "upgrade" in text_lower, (
                    f"Expected upgrade/v1.1 language in {rel}"
                )
            else:
                assert phrase.lower() in text_lower, f"Missing key buyer phrase {phrase!r} in {rel}"


def test_honesty_markers_in_main_policy_files() -> None:
    """At least the main policy files must carry honesty language."""
    root = Path(__file__).resolve().parents[1]
    main_policy = ["README.md", "SALES.md", "LAUNCH-ASSETS.md"]
    for rel in main_policy:
        p = root / rel
        if not p.exists():
            continue
        text = p.read_text(encoding="utf-8", errors="replace").lower()
        has = any(marker.lower() in text for marker in HONESTY_MARKERS)
        assert has, f"{rel} is missing required honesty marker language"
