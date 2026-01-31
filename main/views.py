from django.shortcuts import render,redirect
from .models import *

def students_view(request):
    students=Student.objects.all()
    context={
        "students": students,
        "turi": "Barcha"
    }
    return render(request,"students.html",context)

def home_view(request):
    return render(request,"index.html")

def rejalar_view(request):
    rejalar=Reja.objects.all()
    students=Student.objects.all()
    context={
        "rejalar": rejalar,
        "turi": "Barcha",
        "students": students
    }
    return render(request,"rejalar.html",context)

def bajarilmagan_view(request):
    rejalar=Reja.objects.filter(bajarildi=False)
    context={
        "rejalar": rejalar,
        "turi": "Bajarilmagan"
    }
    return render(request,"rejalar.html",context)

def bitiruvchilar_view(request):
    students=Student.objects.filter(kurs__gt=2)
    context={
        "students": students,
        "turi": "Bitiruvchi"
    }
    return render(request,"students.html",context)

def reja_delete_confirm_view(request,reja_id):
    reja=Reja.objects.get(id=reja_id)
    context={
        "nom": reja.sarlavha,
        "no_link": f"/rejalar/",
        "yes_link": f"/rejalar/{reja.id}/delete/"
    }
    return render(request,"delete_confirm.html",context)

def reja_delete_view(request,reja_id):
    Reja.objects.get(id=reja_id).delete()
    return redirect("/rejalar/")

def add_reja_view(request):
    reja=Reja(
        sarlavha=request.POST.get("sarlavha"),
        batafsil=request.POST.get("batafsil"),
        sana=request.POST.get("sana"),
        bajarildi=True if request.POST.get("bajarildi")=="on" else False,
        student=Student.objects.get(id=request.POST.get("student_id"))
    )
    reja.save()
    return redirect("/rejalar/")

def gt_20_view(request):
    students=Student.objects.filter(yosh__gt=20)
    context={
        "turi": "Yoshi 20dan katta ",
        "students": students
    }
    return render(request,"students.html",context)

def bitiruvchi_reja_view(request):
    students=Student.objects.filter(kurs__gt=2)
    context={
        "students": students
    }
    return render(request,"bit-student-reja.html",context)

def student_info_view(request,student_id):
    student=Student.objects.get(id=student_id)
    context={
        "student": student
    }
    return render(request,"student_info.html",context)