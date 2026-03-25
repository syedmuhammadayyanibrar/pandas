import numpy as np
from pandas import DataFrame

def test_update_index_dtype_mismatch_warning():
    df_int = DataFrame({'col': ['foo', 'bar', np.nan]}, index=[1, 2, 3])
    df_obj = DataFrame({'col': [np.nan, np.nan, 'baz']}, index=['1', '2', '3'])
    df_int.update(df_obj)
    assert df_int.loc[3, 'col'] == 'baz'
