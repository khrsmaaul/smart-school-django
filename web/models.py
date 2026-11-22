from django.db import models

class PesanKontak(models.Model):
    nama = models.CharField(max_length=100)
    nomor_telepon = models.CharField(max_length=20)
    pesan = models.TextField()
    tanggal_kirim = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nama} - {self.nomor_telepon}"

class Statistik(models.Model):
    PILIHAN_IKON = [
        ('users', 'Ikon Siswa / Pengajar (Orang)'),
        ('star', 'Ikon Program Unggulan (Bintang)'),
        ('badge', 'Ikon Kelulusan (Lencana Centang)'),
    ]
    
    ikon = models.CharField(max_length=20, choices=PILIHAN_IKON, default='users')
    nilai = models.CharField(max_length=50, help_text="Contoh: 5000+ atau 100%")
    label = models.CharField(max_length=100, help_text="Contoh: Siswa atau Tingkat Kelulusan")
    urutan = models.PositiveIntegerField(default=1, help_text="Urutan tampil dari kiri ke kanan")

    class Meta:
        ordering = ['urutan']
        verbose_name_plural = "Statistik"

    def __str__(self):
        return f"{self.nilai} - {self.label}"

class ProgramUnggulan(models.Model):
    PILIHAN_IKON = [
        ('tech', 'Ikon Teknologi / Komputer'),
        ('science', 'Ikon Sains / Planet'),
        ('leadership', 'Ikon Kepemimpinan / Komunikasi'),
    ]
    
    ikon = models.CharField(max_length=20, choices=PILIHAN_IKON, default='tech')
    deskripsi = models.TextField(help_text="Contoh: Program pembelajaran berbasis teknologi...")
    urutan = models.PositiveIntegerField(default=1, help_text="Urutan tampil dari atas ke bawah")

    class Meta:
        ordering = ['urutan']
        verbose_name_plural = "Program Unggulan"

    def __str__(self):
        return f"{self.urutan}. {self.deskripsi[:45]}..."