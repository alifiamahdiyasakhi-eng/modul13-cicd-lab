
import pytest
from sync_service import sinkronisasi_data


def test_sinkronisasi_berhasil():
    data = ["A", "B", "C"]

    hasil = sinkronisasi_data(data)

    assert hasil["status"] == "success"
    assert hasil["jumlah_data"] == 3


def test_data_kosong():
    hasil = sinkronisasi_data([])

    assert hasil["jumlah_data"] == 0


def test_data_tidak_valid():
    with pytest.raises(ValueError):
        sinkronisasi_data("bukan list")
