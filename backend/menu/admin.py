from django.contrib import admin
from .models import * 

# Register your models here.
model_list = [OptionGroup, Category, Item, Option]
admin.site.register(model_list)