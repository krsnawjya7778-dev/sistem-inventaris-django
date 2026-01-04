from django.shortcuts import render, redirect, get_object_or_404
from .models import Barang
from .forms import BarangForm

# READ (Tampil Data)
def index(request):
    items = Barang.objects.all().order_by('-tanggal_masuk')
    return render(request, 'gudang/index.html', {'items': items})

# CREATE (Tambah Data)
def tambah(request):
    if request.method == 'POST':
        form = BarangForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = BarangForm()
    return render(request, 'gudang/form.html', {'form': form, 'title': 'Tambah Barang'})

# UPDATE (Edit Data)
def edit(request, id):
    item = get_object_or_404(Barang, id=id)
    if request.method == 'POST':
        form = BarangForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = BarangForm(instance=item)
    return render(request, 'gudang/form.html', {'form': form, 'title': 'Edit Barang'})

# DELETE (Hapus Data)
def hapus(request, id):
    item = get_object_or_404(Barang, id=id)
    item.delete()
    return redirect('index')