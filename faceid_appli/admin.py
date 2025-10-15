from django.contrib import admin
from .models import User, RecognitionLog, AdminUser

admin.site.register(User)
admin.site.register(RecognitionLog)
admin.site.register(AdminUser)