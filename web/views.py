from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from .models import PesanKontak, Statistik, ProgramUnggulan

def landing_page(request):
    if request.method == 'POST':
        nama = request.POST.get('name')
        nomor = request.POST.get('nomor')
        pesan = request.POST.get('message')
        
        PesanKontak.objects.create(
            nama=nama,
            nomor_telepon=nomor,
            pesan=pesan
        )
        return redirect('/#kontak')
        
    daftar_statistik = Statistik.objects.all()
    daftar_program = ProgramUnggulan.objects.all()
    return render(request, 'index-landingPage.html', {
        'daftar_statistik': daftar_statistik,
        'daftar_program': daftar_program,
    })

def login_page(request):
    # Kalau sudah login, langsung lempar ke dashboard admin
    if request.user.is_authenticated:
        return redirect('/admin/')

    error = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        remember = request.POST.get('remember')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if not remember:
                request.session.set_expiry(0) # Sesi habis saat browser ditutup
            return redirect('/admin/')
        else:
            error = "Username atau password salah!"

    return render(request, 'login.html', {'error': error})