from lark.indenter import PythonIndenter


def test_python_indenter_uses_four_column_tabs():
    assert PythonIndenter().tab_len == 4
