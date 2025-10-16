print ('========tugas pertemuan 4==========')

Nama_Karyawan = input('Masukan Nama Karyawan: ')
Gol_jabatan = input('Pilih Jabatan [1/2/3]: ')
Pendidikan = input('Pilih Pendidikan[SMA/D1/D3/S1]: ')
Jam_kerja = int(input('Masukan Jam Kerja: '))

gaji_pokok = 300000

if Gol_jabatan == '1':
    tunj_jabatan = 0.05 * gaji_pokok
elif Gol_jabatan == '2':
    tunj_jabatan = 0.10 * gaji_pokok
elif Gol_jabatan == '3':
    tunj_jabatan = 0.15 * gaji_pokok
else:
    tunj_jabatan = 0
    print('Golongan jabatan tidak valid')

if Pendidikan == 'SMA':
    tunj_pendidikan = 0.025 * gaji_pokok
elif Pendidikan == 'D1':
    tunj_pendidikan = 0.05 * gaji_pokok
elif Pendidikan == 'D3':
    tunj_pendidikan = 0.20 * gaji_pokok
elif Pendidikan == 'S1':
    tunj_pendidikan = 0.30 * gaji_pokok
else:
    tunj_pendidikan = 0
    print('Pendidikan tidak valid')

if Jam_kerja > 8:
    lembur = (Jam_kerja - 8) * 3500
else:
    lembur = 0
total_gaji = gaji_pokok + tunj_jabatan + tunj_pendidikan + lembur
print('==============================')
print('Nama Karyawan :', Nama_Karyawan)
print('Golongan Jabatan :', Gol_jabatan)
print('Pendidikan :', Pendidikan)
print('Jam Kerja :', Jam_kerja)
print('Gaji Pokok :', gaji_pokok)
print('Tunjangan Jabatan :', tunj_jabatan)
print('Tunjangan Pendidikan :', tunj_pendidikan)
print('Lembur :', lembur)
print('Total Gaji :', total_gaji)