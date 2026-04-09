from flask import Flask, render_template, send_from_directory
from pathlib import Path
import os

app = Flask(__name__)

PROFILE = {
    "name": "Muhammad Iqbal Ardiansyah",
    "title": "Mahasiswa Teknik Rekayasa Konstruksi Bangunan Air - ITS",
    "tagline": "Berfokus pada konstruksi sumber daya air, kerja lapangan, organisasi, dan pengalaman magang proyek.",
    "summary": (
        "Saya adalah mahasiswa Institut Teknologi Sepuluh Nopember (ITS) yang memiliki minat pada manajemen proyek, "
        "perencanaan konstruksi, pengelolaan sumber daya air, dan analisis teknis. Saya terbiasa bekerja dalam tim, "
        "aktif dalam organisasi, serta memiliki pengalaman magang dan pekerjaan lapangan pada proyek infrastruktur."
    ),
    "focus": [
        "Konstruksi dan Infrastruktur Sumber Daya Air",
        "Survey Lapangan dan Analisis Teknis",
        "Organisasi, Koordinasi, dan Teamwork"
    ],
    "contacts": {
        "email": "miqbalaardiansyah17@gmail.com",
        "phone": "08132409169",
        "social": "@miqbal17",
        "website": "https://heylink.me/Iqbal17"
    },
    "education": [
        {
            "institution": "Institut Teknologi Sepuluh Nopember (ITS)",
            "year": "2022 - Sekarang",
            "desc": "Menempuh studi pada bidang manajemen sumber daya air, hidrolika, konstruksi, dan proyek terkait bangunan air."
        },
        {
            "institution": "SMAN 3 Taruna Angkasa",
            "year": "Lulus 2019",
            "desc": "Membangun disiplin, kepemimpinan, kemandirian, dan kerja sama tim melalui lingkungan pendidikan berbasis kedisiplinan."
        }
    ],
    "projects": [
        {
            "title": "Musrenbang Surabaya 2022",
            "goal": "Memahami penguatan infrastruktur dasar kota, khususnya sistem drainase untuk mengurangi risiko banjir.",
            "method": "Observasi lapangan, koordinasi dengan pihak terkait, dokumentasi kegiatan, dan analisis kebutuhan infrastruktur.",
            "result": "Menambah pemahaman praktis tentang perencanaan drainase perkotaan dan kolaborasi antarinstansi."
        },
        {
            "title": "Field Engineer - Penanganan Darurat Bendungan Gondang Kerik 2023",
            "goal": "Mendukung identifikasi kerusakan dan penanganan awal pada kondisi darurat bendungan.",
            "method": "Pengamatan lapangan, diskusi teknis, pendataan kondisi eksisting, dan penyusunan rekomendasi awal.",
            "result": "Memperkuat pengalaman analisis teknis lapangan dan kolaborasi untuk penanganan infrastruktur sumber daya air."
        },
        {
            "title": "Field Surveyor - Survei Irigasi Madura 2025",
            "goal": "Mengumpulkan data primer mengenai kondisi jaringan irigasi dan kebutuhan air pertanian.",
            "method": "Survei lapangan, pencatatan data primer, analisis hasil, dan penyusunan rekomendasi teknis.",
            "result": "Menghasilkan data lapangan yang berguna untuk evaluasi teknis dan perencanaan irigasi."
        }
    ],
    "organizations": [
        {
            "name": "Dies Natalis ITS",
            "year": "2024",
            "role": "Panitia / Tim kegiatan olahraga",
            "desc": "Terlibat dalam koordinasi kegiatan, kerja sama tim, dan memastikan jalannya pertandingan berlangsung lancar, sportif, dan meriah."
        },
        {
            "name": "GERIGI ITS",
            "year": "2024 - 2025",
            "role": "Panitia orientasi mahasiswa baru",
            "desc": "Mendukung rangkaian orientasi mahasiswa baru, membangun komunikasi antarpanitia, serta berkontribusi pada pengembangan soft skill kepemimpinan."
        },
        {
            "name": "HMDS 2025",
            "year": "2025",
            "role": "Pengurus Himpunan Mahasiswa",
            "desc": "Terlibat dalam kegiatan akademik, sosial, dan pengembangan mahasiswa serta ikut menjalankan berbagai program kerja organisasi."
        }
    ],
    "internships": [
        {
            "company": "PT Brantas Abipraya",
            "project": "Proyek Bendungan Bener, Purworejo, Jawa Tengah",
            "role": "Peserta Magang / Internship",
            "desc": "Mengikuti kegiatan magang pada proyek strategis nasional Bendungan Bener dan terlibat dalam pengawasan konstruksi, pekerjaan struktur, serta pengendalian mutu."
        }
    ],
    "skills_technical": [
        "AutoCAD", "HEC-RAS", "SWMM", "EPANET", "Delft3D", "ArcGIS", "SketchUp", "Ocean Data View", "Microsoft Excel"
    ],
    "skills_soft": [
        "Leadership", "Teamwork", "Communication", "Coordination", "Problem Solving", "Adaptability", "Time Management"
    ],
}


@app.route('/')
def index():
    return render_template('index.html', profile=PROFILE)


@app.route('/download-cv')
def download_cv():
    docs = Path(app.static_folder) / 'docs'
    return send_from_directory(docs, 'PORTOFOLIO_IQBAL.pdf', as_attachment=True)


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)

    
