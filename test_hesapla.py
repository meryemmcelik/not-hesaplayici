import pytest
from hesapla import gereken_not


def test_normal_durum():
    assert gereken_not(50, 0.4, 60, 50) == pytest.approx(66.67, abs=0.01)


def test_baraj_devreye_girer():
    assert gereken_not(100, 0.4, 60, 50) == 50


def test_barajsiz():
    assert gereken_not(100, 0.4, 60) == pytest.approx(33.33, abs=0.01)


def test_gecmek_imkansiz():
    assert gereken_not(0, 0.4, 70, 50) > 100