from django.contrib import admin
from .models import *

class RejaInline(admin.StackedInline):
    model=Reja

class StudentAdmin(admin.ModelAdmin):
    list_display=("id","ism","yosh","kurs")
    list_display_links=("id","ism")
    list_filter=("kurs",)
    search_fields=("ism",)
    list_per_page=50
    list_max_show_all=100
    inlines=(RejaInline,)
    list_editable=("yosh","kurs",)

admin.site.register(Student,StudentAdmin)

class RejaAdmin(admin.ModelAdmin):
    list_display=("id","student","sarlavha","batafsil","sana","bajarildi")
    list_display_links=("id","sarlavha")
    list_filter=("bajarildi",)
    search_fields=("sarlavha",)
    list_per_page=50
    list_max_show_all=100

admin.site.register(Reja,RejaAdmin)

