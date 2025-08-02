from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin

try:
    admin.site.register(User, UserAdmin)
except admin.sites.AlreadyRegistered:
    pass

from Base_App.models import *
admin.site.site_header = "Rahul's Admin Portal"
admin.site.site_title = "Admin Dashboard"
admin.site.index_title = "Welcome to the Control Center"

admin.site.register(ItemList)
admin.site.register(Items)      
admin.site.register(AboutUs)
admin.site.register(Feedback)
admin.site.register(BookTable)
# Register your models here.