# views.py
import os
from django.http import HttpResponse
from openpyxl import load_workbook
from django.conf import settings
from .models import Texnika

def excel(request):
    # faqat bitta fayl: media/kassa.xlsx
    filepath = os.path.join(settings.MEDIA_ROOT, "kassa.xlsx")

    # Excel fayl topilmasa xato qaytaradi
    if not os.path.exists(filepath):
        return HttpResponse("❌ kassa.xlsx topilmadi, avval media papkaga qo‘ying!", status=404)

    # Mavjud faylni ochamiz
    workbook = load_workbook(filepath)
    worksheet = workbook.active

    # Admin paneldagi yozuvlarni olish
    texnikalar = Texnika.objects.all()

    # Har bir yozuvni ketma-ket qo‘shamiz (qayta yozmasdan)
    for t in texnikalar:
        worksheet.append([
            t.sana.strftime("%d-%m-%Y") if t.sana else "",
            t.status,
            t.summa,
            t.turi,
            t.texnika_nomi,
            t.egasi,
            t.telefon_raqami,
            t.qabul_qiluvchi,
            t.bajaruvchi,
            t.tamirlangan_qismi,
            t.rasxod,
            t.tolov_turi,
        ])

    # O‘sha faylni yangilab saqlaymiz
    workbook.save(filepath)

    # Foydalanuvchiga yuklab beramiz
    with open(filepath, "rb") as f:
        response = HttpResponse(
            f.read(),
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        response["Content-Disposition"] = 'attachment; filename=kassa.xlsx'
        return response