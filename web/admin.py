from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import PesanKontak, Statistik, ProgramUnggulan

@admin.register(PesanKontak)
class PesanKontakAdmin(admin.ModelAdmin):
    list_display = ('nama', 'nomor_telepon', 'pesan', 'tanggal_kirim')
    search_fields = ('nama', 'nomor_telepon', 'pesan')
    list_filter = ('tanggal_kirim',)

@admin.register(Statistik)
class StatistikAdmin(admin.ModelAdmin):
    list_display = ('urutan', 'nilai', 'label', 'ikon')
    list_editable = ('nilai', 'label', 'urutan')
    list_display_links = ('ikon',)

@admin.register(ProgramUnggulan)
class ProgramUnggulanAdmin(admin.ModelAdmin):
    list_display = ('urutan', 'deskripsi', 'ikon')
    list_editable = ('deskripsi', 'urutan')
    list_display_links = ('ikon',)