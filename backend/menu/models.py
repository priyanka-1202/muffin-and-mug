from django.db import models

# Create your models here.
class OptionGroup(models.Model):
    name = models.CharField(max_length=100)
    is_required = models.BooleanField(default=False)
    allow_multiple = models.BooleanField(default=False)
    display_order = models.IntegerField(default=0)
    
    def __str__(self):
        return self.name
    
class Category(models.Model):
    name = models.CharField(max_length=100)
    option_groups = models.ManyToManyField(OptionGroup, related_name='categories', blank=True)
    def __str__(self):
        return self.name
    
TEMPERATURE_CHOICES = (
    ('hot', 'Hot'),
    ('cold', 'Cold'),
    )

DRINK_CHOICES = (
    ('tea', 'Tea'),
    ('coffee', 'Coffee'),
    ('hot_chocolate', 'Hot Chocolate'),
    ('cold_cocoa', 'Cold Cocoa'),
)
class Item(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='items')
    base_price = models.DecimalField(max_digits=6, decimal_places=2)
    temperature = models.CharField(max_length=10, choices=TEMPERATURE_CHOICES, null=True, blank=True)
    drink_type = models.CharField(max_length=30, choices=DRINK_CHOICES, null=True, blank=True)
    is_available = models.BooleanField(default=True)
    
    def __str__(self):
        return self.name


class Option(models.Model):
    option_group = models.ForeignKey(OptionGroup, on_delete=models.CASCADE, related_name='options')
    name = models.CharField(max_length=100)
    price_delta = models.DecimalField(max_digits=6, decimal_places=2, default=0)

    def __str__(self):
        return self.name
