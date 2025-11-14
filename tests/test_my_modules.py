import pytest

import module_1.my_module_1 as m1
import module_2.my_module_2 as m2

@pytest.mark.parametrize(
    "function_to_be_tested",
    # 100% code coverage in modules 1 and 2, but 0% in module 3.
    [pytest.param(m1.this_is_my_main_function), pytest.param(m2.this_is_my_main_function)]
)
def test_this_is_my_main_function(function_to_be_tested):

    assert function_to_be_tested() is None
