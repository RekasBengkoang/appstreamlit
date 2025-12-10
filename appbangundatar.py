import streamlit as st
import math

# halaman utama
st.title('aplikasi perhitungan luas bangun datar')
st.header('ini buatan anak SI')

menu = st.sidebar.selectbox('Pilih Aplikasi',['luas persegi', 'luas segitiga', 'luas lingkaran', 'luas persegi panjang'])

if menu == 'luas persegi':
    st.write(':balloon: ini halaman untuk menghitung luas persegi :balloon:')
    st.image('https://www.doyanblog.com/wp-content/uploads/2023/05/rumus-luas-persegi.jpg', caption='ini gambarnya guys')
    sisi = st.number_input('silahkan masukkan sisi', min_value=0)
    if st.button('Hasil'):
        luas = sisi * sisi
        st.write(f'luas persegi adalah {luas}')

elif menu == 'luas segitiga':
    st.write(':balloon: ini halaman untuk menghitung luas segitiga :balloon:')
    st.image('https://www.doyanblog.com/wp-content/uploads/2023/06/rumus-luas-segitiga-sama-sisi.jpg', caption='ini gambarnya guys')
    def segitiga(alas, tinggi):
        return 0.5 * alas * tinggi
    alas = st.number_input('Masukkan Alas', min_value=0)
    tinggi = st.number_input('Masukkan Tinggi', min_value=0)
    if st.button('Hasil'):
        luas = segitiga (alas, tinggi)
        st.write(f'Luas segitiga adalah {luas}')

elif menu == 'luas lingkaran':
    st.write(':balloon: ini halaman untuk menghitung luas lingkaran :balloon:')
    st.image('https://i.pinimg.com/736x/e3/ec/fc/e3ecfc747bbfe1186aa4992e19ea8596.jpg', caption='ini gambarnya guys')
    r = st.number_input('Silahkan masukkan jari-jari', min_value=0)

    if st.button('Hasil'):
        luas = math.pi * r * r
        st.write(f'luas lingkaran adalah {luas:.2f}')
     
elif menu == 'luas persegi panjang':
    st.write(':balloon: ini halaman untuk menghitung luas persegi panjang :balloon:')
    st.image('https://www.doyanblog.com/wp-content/uploads/2023/05/rumus-luas-persegi-panjang.jpg.webp', caption='ini gambarnya guys')
    def persegipanjang(panjang, lebar):
        return panjang * lebar
    panjang = st.number_input('Masukkan Panjang', min_value=0)
    lebar = st.number_input('Masukkan Lebar', min_value=0)

    if st.button('Hasil'):
        luas = persegipanjang (panjang, lebar)
        st.write(f'Luas Persegi Panjang adalah {luas}')