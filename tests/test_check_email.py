from mail_2 import check_email
import pytest

@pytest.mark.parametrize("mail,expected",(
    ('Helloworld@.ru', True),
    ('расчет@маил.ру', True),
    ('printer@email@net', False),
    (' em@il.ru', False)
))
def test_check_email(email,expected):
    assert check_email(email) == expected