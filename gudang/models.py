from django.db import models

class Barang(models.Model):
    nama_barang = models.CharField(max_length=100)
    jumlah = models.IntegerField()
    harga = models.DecimalField(max_digits=10, decimal_places=2)
    tanggal_masuk = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nama_barang