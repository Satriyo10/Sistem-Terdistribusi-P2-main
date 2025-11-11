from django.shortcuts import render
from django.views.generic import ListView , DetailView, CreateView ,UpdateView, DeleteView
from .models import Warga , Pengaduan
from django.views.generic import DetailView
from django.urls import reverse_lazy
from .forms import WargaForm
from .forms import PengaduanForm
from rest_framework.generics import ListAPIView, RetrieveAPIView
from .serializers import WargaSerializer, PengaduanSerializer
from rest_framework import viewsets

# Create your views here.

class WargaListView(ListView):
    model = Warga

class WargaDetailView(DetailView):
    model = Warga

class PengaduanListView(ListView):
    model = Pengaduan
    template_name = 'warga/pengaduan_list.html'  # path template
    context_object_name = 'pengaduan_list'        # nama variabel di template

class PengaduanDetailView(DetailView):
    model = Pengaduan
    template_name = 'warga/pengaduan_detail.html'
    context_object_name = 'pengaduan'

class WargaCreateView(CreateView):
    model = Warga
    form_class = WargaForm
    template_name = 'warga/warga_form.html'
    success_url = reverse_lazy('warga-list') 

class PengaduanCreateView(CreateView):
    model = Pengaduan
    form_class = PengaduanForm
    template_name = 'warga/pengaduan_form.html'
    success_url = reverse_lazy('warga-list')

class WargaUpdateView(UpdateView):
    model = Warga
    form_class = WargaForm
    template_name = 'warga/warga_form.html' # Kita pakai template yang sama
    success_url = reverse_lazy('warga-list')

class WargaDeleteView(DeleteView):
    model = Warga
    template_name = 'warga/warga_confirm_delete.html'
    success_url = reverse_lazy('warga-list')

class PengaduanUpdateView(UpdateView):
    model = Pengaduan
    form_class = PengaduanForm
    template_name = 'warga/pengaduan_form.html' # Kita pakai template yang sama
    success_url = reverse_lazy('pengaduan_list')

class WargaDeleteView(DeleteView):
    model = Pengaduan
    template_name = 'warga/pengaduan_confirm_delete.html'
    success_url = reverse_lazy('pengaduan_list')

#class WargaListAPIView(ListAPIView):
#   queryset = Warga.objects.all()
#   serializer_class = WargaSerializer

#CLass WargaDetailAPIView(RetrieveAPIView):
#    queryset = Warga.objects.all()
#    serializer_class = WargaSerializer

class PengaduanListAPIView(ListAPIView):
    queryset = Pengaduan.objects.all()
    serializer_class = PengaduanSerializer

class PengaduanDetailAPIView(RetrieveAPIView):
    queryset = Pengaduan.objects.all()
    serializer_class = PengaduanSerializer

class WargaViewset(viewsets.ModelViewSet):
    queryset = Pengaduan.objects.all().order_by('-tanggal_lapor')
    serializer_class = PengaduanSerializer