from django.contrib import admin
from .models import Category, Item, Sale, Purchase, Seller   # 👈 sirf jo models exist karte hain unhi ko import karo

# Admin register
admin.site.register(Category)
admin.site.register(Item)
admin.site.register(Sale)
admin.site.register(Purchase)
admin.site.register(Seller)
