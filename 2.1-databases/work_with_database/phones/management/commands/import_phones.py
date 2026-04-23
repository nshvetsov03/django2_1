import csv
from django.core.management.base import BaseCommand
from phones.models import Phone
from django.utils.text import slugify


class Command(BaseCommand):
    help = 'Импортирует телефоны из CSV-файла в базу данных'

    def handle(self, *args, **options):
        Phone.objects.all().delete()

        with open('phones.csv', 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)

            for row in reader:
                Phone.objects.create(
                    name=row['name'],
                    price=int(row['price']),
                    image=row['image'],
                    release_date=row['release_date'],
                    lte_exists=row['lte_exists'].lower() == 'true',
                    slug=slugify(row['name'])
                )

        self.stdout.write(self.style.SUCCESS('Телефоны успешно импортированы!'))