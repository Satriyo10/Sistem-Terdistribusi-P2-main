from django.urls import path
from .views import WargaListView,WargaDetailView,PengaduanListView,PengaduanDetailView,WargaCreateView,PengaduanCreateView,WargaUpdateView,WargaDeleteView,PengaduanUpdateView

urlpatterns = [
    path('warga/', WargaListView.as_view(), name='warga-list'),
    path('<int:pk>/', WargaDetailView.as_view(), name='warga-detail'),
    path('pengaduan/', PengaduanListView.as_view(), name='pengaduan_list'),
    path('pengaduan/<int:pk>/', PengaduanDetailView.as_view(), name='pengaduan_detail'),
    path('', WargaListView.as_view(), name='warga-list'),
    path('tambah/', WargaCreateView.as_view(), name='warga-tambah'), 
    path('pengaduan/tambah/', PengaduanCreateView.as_view(), name='tambah_pengaduan'),
    path('<int:pk>/', WargaDetailView.as_view(), name='warga-detail'),
    path('<int:pk>/edit/', WargaUpdateView.as_view(), name='warga-edit'), 
    path('<int:pk>/edit/', WargaUpdateView.as_view(), name='warga-edit'),
    path('<int:pk>/hapus/', WargaDeleteView.as_view(), name='warga-hapus'),
    path('pengaduan/<int:pk>/', PengaduanUpdateView.as_view(), name='pengaduan_detail'),
    path('pengaduan/<int:pk>/edit/', PengaduanUpdateView.as_view(), name='pengaduan_edit'),
    path('pengaduan/<int:pk>/hapus/', PengaduanUpdateView.as_view(), name='pengaduan_hapus'), 

    ]

