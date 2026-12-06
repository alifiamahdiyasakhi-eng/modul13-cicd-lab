
def sinkronisasi_data(data):
    if not isinstance(data, list):
        raise ValueError("Data harus berupa list")

    return {
        "status": "success",
        "jumlah_data": len(data)
    }


if __name__ == "__main__":
    data = ["Data 1", "Data 2", "Data 3"]

    hasil = sinkronisasi_data(data)

    print("Hasil Sinkronisasi:", hasil)
