import numpy as np
import pytest
from pandas import DataFrame
import pandas._testing as tm

def test_update_index_dtype_mismatch_warning():
    # GH#55969 / GH#42785 style regression test
    df_int = DataFrame({'col': ['foo', 'bar', np.nan]}, index=[1, 2, 3])
    df_obj = DataFrame({'col': [np.nan, np.nan, 'baz']}, index=['1', '2', '3'])
    
    # This is where the update fails to find a match
    df_int.update(df_obj)
    
    # Assertion to prove the bug exists
    assert df_int.loc[3, 'col'] == 'baz'
