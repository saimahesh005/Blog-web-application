from typing import Any
from blog.models import Category
from django.core.management.base import BaseCommand

class Command(BaseCommand):
    help = 'This command inserts category data'

    def handle(self, *args, **kwargs):
    #    deleting existing data in post table
        Category.objects.all().delete()
       
        Categories=[ "sports","Technology",
                "science","art", "food"]
          
        for category_name in Categories:
            Category.objects.create(name= category_name)
        self.stdout.write(self.style.SUCCESS('Successfully inserted category data'))
        