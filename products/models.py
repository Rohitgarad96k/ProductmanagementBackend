from django.db import models

class Product(models.Model):
    GST_CHOICES = (
        ('CGST+SGST', 'CGST + SGST'),
        ('IGST', 'IGST'),
    )
    
    product_code = models.CharField(max_length=20, unique=True, blank=True)
    name = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    gst_applicable = models.BooleanField(default=False)
    gst_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
    gst_type = models.CharField(max_length=20, choices=GST_CHOICES, blank=True, null=True)
    cgst_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
    sgst_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
    igst_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.product_code:
            last_product = Product.objects.all().order_by('id').last()
            if last_product:
                self.product_code = f"PRD{last_product.id + 1:04d}"
            else:
                self.product_code = "PRD0001"
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name