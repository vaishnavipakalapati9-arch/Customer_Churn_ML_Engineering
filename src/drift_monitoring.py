import numpy as np
import pandas as pd


def calculate_numeric_psi(reference, current, bins=10):
    """
    Calculate PSI for a numerical feature.
    Reference: training data.
    Current: incoming data.
    """

    reference = pd.Series(reference).dropna().astype(float)
    current = pd.Series(current).dropna().astype(float)

    if reference.empty or current.empty:
        raise ValueError("Both datasets must contain numeric values.")

    # Create bins using reference-data quantiles
    quantiles = np.linspace(0, 1, bins + 1)
    edges = np.unique(reference.quantile(quantiles).to_numpy())

    if len(edges) < 2:
        edges = np.array([
            reference.min() - 1,
            reference.max() + 1
        ])

    edges[0] = -np.inf
    edges[-1] = np.inf

    ref_counts = pd.cut(
        reference, bins=edges, include_lowest=True
    ).value_counts(sort=False)

    cur_counts = pd.cut(
        current, bins=edges, include_lowest=True
    ).value_counts(sort=False)

    ref_pct = ref_counts / len(reference)
    cur_pct = cur_counts / len(current)

    epsilon = 0.0001
    ref_pct = ref_pct.clip(lower=epsilon)
    cur_pct = cur_pct.clip(lower=epsilon)

    psi = np.sum(
        (cur_pct - ref_pct) *
        np.log(cur_pct / ref_pct)
    )

    return float(psi)


def calculate_categorical_psi(reference, current):
    """
    Calculate PSI for a categorical feature.
    """

    reference = pd.Series(reference).fillna("Missing").astype(str)
    current = pd.Series(current).fillna("Missing").astype(str)

    categories = sorted(set(reference) | set(current))

    ref_pct = (
        reference.value_counts(normalize=True)
        .reindex(categories, fill_value=0)
    )

    cur_pct = (
        current.value_counts(normalize=True)
        .reindex(categories, fill_value=0)
    )

    epsilon = 0.0001
    ref_pct = ref_pct.clip(lower=epsilon)
    cur_pct = cur_pct.clip(lower=epsilon)

    psi = np.sum(
        (cur_pct - ref_pct) *
        np.log(cur_pct / ref_pct)
    )

    return float(psi)
