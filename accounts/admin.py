from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, UserProfile


admin.site.site_header = "پنل مدیریت CryptoAlert"
admin.site.site_title = "مدیریت سامانه"
admin.site.index_title = "به پنل مدیریت خوش آمدید"

admin.site.register(User, UserAdmin)
admin.site.register(UserProfile)