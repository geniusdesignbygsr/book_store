from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils.text import slugify

class Author(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

# Create your models here.
class Book (models.Model):
    title = models.CharField(max_length=50)
    rating = models.IntegerField( validators = [MinValueValidator(1), MaxValueValidator(5)])
    author = models.ForeignKey(Author, on_delete=models.CASCADE, null=True)
    is_bestselling = models.BooleanField(default=False)
    slug = models.SlugField(unique=True, blank=True, db_index=True)

    def save(self, *args, **kwargs):
        # Automatically create slug from title
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        # Returns the canonical URL of this book
        return reverse('book-detail', kwargs={'slug': self.slug})

    def __str__(self):
        return f"{self.title} ({self.rating})"

