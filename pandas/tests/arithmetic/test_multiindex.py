
def test_multiindex_arithmetic_preserves_categorical_levels():
    # GH#42785
    import pandas as pd
    import pandas._testing as tm

    v0 = pd.CategoricalIndex([10, 20, 30], categories=[10, 20, 30], ordered=True, name="V0")
    v1 = pd.CategoricalIndex(["B", "A"], categories=["B", "A"], ordered=True, name="V1")
    v2 = pd.CategoricalIndex(["X", "Y"], categories=["X", "Y"], name="V2")

    idx = pd.MultiIndex.from_product([v0, v1, v2])
    s = pd.Series(range(12), index=idx)

    # Note: Using groupby level instead of sum(level=) as it's the modern way
    norm = s.groupby(level=["V1", "V2"]).sum()
    result = s.div(norm, axis=0)

    # Validation: Check all levels are still CategoricalIndex
    for i in range(result.index.nlevels):
        assert isinstance(result.index.levels[i], pd.CategoricalIndex), f"Level {i} lost CategoricalIndex type"
