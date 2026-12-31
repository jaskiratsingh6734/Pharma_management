from django.contrib import admin
from . import models as md


admin.site.register(md.purchaseDetails)
admin.site.register(md.medicineDetails)
admin.site.register(md.customerManagements)
admin.site.register(md.employDetails)
admin.site.register(md.Dealers)

# Register your models here.
