from django.shortcuts import render, get_object_or_404
from .models import Medicine

# Create your views here.

def medicine_list(request):
    medicines = Medicine.objects.all()
    return render(request, 'medicines/medicine_list.html',{'medicines': medicines})


def medicine_detail(request, id):
    medicine = get_object_or_404(Medicine, id=id)

    return render(request, 'medicines/medicine_detail.html',{'medicine': medicine})