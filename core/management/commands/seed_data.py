from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from menu.models import Category, Food
from core.models import GalleryImage
from decimal import Decimal

class Command(BaseCommand):
    help = 'Seeds initial restaurant categories, authentic dishes, gallery photos, and superuser'

    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE("Seeding TEMPTATION restaurant database..."))

        # 1. Create Superuser if not exists
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@temptation.com', 'admin123', first_name="Master", last_name="Admin")
            self.stdout.write(self.style.SUCCESS("Created Superuser: admin (password: admin123)"))
        else:
            self.stdout.write("Superuser 'admin' already exists.")

        # 2. Categories
        categories_data = [
            {
                'name': 'Breakfast',
                'icon': 'bi-sun',
                'description': 'Energizing traditional breakfast favorites, South Indian classics, and freshly brewed coffees.'
            },
            {
                'name': 'Lunch',
                'icon': 'bi-brightness-high',
                'description': 'Rich royal curries, fragrant biryanis, soft clay-oven tandoori breads, and lavish thalis.'
            },
            {
                'name': 'Dinner',
                'icon': 'bi-moon-stars',
                'description': 'Opulent gourmet evening courses, sizzling appetizers, authentic pasta, and grand dinner thalis.'
            },
        ]

        category_objs = {}
        for cat_info in categories_data:
            cat, created = Category.objects.get_or_create(
                name=cat_info['name'],
                defaults={'icon': cat_info['icon'], 'description': cat_info['description']}
            )
            category_objs[cat.name] = cat
            if created:
                self.stdout.write(f"Created category: {cat.name}")

        # 3. Dishes
        dishes_data = [
            # BREAKFAST
            {
                'category': 'Breakfast',
                'name': 'Crispy Masala Dosa',
                'description': 'Crisp golden fermented rice crepe stuffed with spiced potato masala, served with coconut chutney and piping hot sambar.',
                'price': Decimal('160.00'),
                'image_url': 'https://images.unsplash.com/photo-1668236543090-82eba5ee5976?w=600&auto=format&fit=crop&q=80',
                'is_veg': True,
                'is_popular': True,
            },
            {
                'category': 'Breakfast',
                'name': 'Steamed Idli Sambar',
                'description': 'Melt-in-mouth fluffy steamed rice cakes accompanied by traditional drumstick lentil sambar and trio of fresh chutneys.',
                'price': Decimal('120.00'),
                'image_url': 'https://images.unsplash.com/photo-1589301760014-d929f3979dbc?w=600&auto=format&fit=crop&q=80',
                'is_veg': True,
                'is_popular': False,
            },
            {
                'category': 'Breakfast',
                'name': 'Amritsari Aloo Paratha',
                'description': 'Whole wheat flatbread stuffed with spiced crushed potatoes and herbs, served with homemade white butter, fresh curd, and pickle.',
                'price': Decimal('140.00'),
                'image_url': 'https://images.unsplash.com/photo-1601050690597-df0568f70950?w=600&auto=format&fit=crop&q=80',
                'is_veg': True,
                'is_popular': True,
            },
            {
                'category': 'Breakfast',
                'name': 'Gourmet Grilled Cheese Sandwich',
                'description': 'Multi-grain bread layered with mozzarella, cheddar, bell peppers, and house basil pesto, toasted to golden crisp perfection.',
                'price': Decimal('150.00'),
                'image_url': 'https://images.unsplash.com/photo-1528735602780-2552fd46c7af?w=600&auto=format&fit=crop&q=80',
                'is_veg': True,
                'is_popular': False,
            },
            {
                'category': 'Breakfast',
                'name': 'Fluffy Buttermilk Pancakes',
                'description': 'Stack of three pillowy soft buttermilk pancakes served with Canadian maple syrup, whipped butter, and fresh wild berries.',
                'price': Decimal('190.00'),
                'image_url': 'https://images.unsplash.com/photo-1567620905732-2d1ec7ab7445?w=600&auto=format&fit=crop&q=80',
                'is_veg': True,
                'is_popular': False,
            },
            {
                'category': 'Breakfast',
                'name': 'Royal Masala Chai & Filter Coffee',
                'description': 'Slow-simmered Assam black tea with crushed cardamom, cinnamon, and ginger, or South Indian frothy filter kaapi.',
                'price': Decimal('70.00'),
                'image_url': 'https://images.unsplash.com/photo-1576092768241-dec231879fc3?w=600&auto=format&fit=crop&q=80',
                'is_veg': True,
                'is_popular': False,
            },

            # LUNCH
            {
                'category': 'Lunch',
                'name': 'Royal Shahi Paneer',
                'description': 'Cubes of fresh cottage cheese simmered in a velvety cashew, melon seed, and fresh cream gravy infused with royal saffron.',
                'price': Decimal('320.00'),
                'image_url': 'https://images.unsplash.com/photo-1631452180519-c014fe946bc7?w=600&auto=format&fit=crop&q=80',
                'is_veg': True,
                'is_popular': True,
            },
            {
                'category': 'Lunch',
                'name': 'Slow-Cooked Dal Makhani',
                'description': 'Whole black lentils and kidney beans slow-cooked overnight on gentle charcoal embers with churned butter and dairy cream.',
                'price': Decimal('280.00'),
                'image_url': 'https://images.unsplash.com/photo-1546833999-b9f581a1996d?w=600&auto=format&fit=crop&q=80',
                'is_veg': True,
                'is_popular': True,
            },
            {
                'category': 'Lunch',
                'name': 'Hyderabadi Dum Veg Biryani',
                'description': 'Long grain aged basmati rice layered with seasonal garden vegetables, mint, caramelized onions, and sealed in clay handi.',
                'price': Decimal('310.00'),
                'image_url': 'https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=600&auto=format&fit=crop&q=80',
                'is_veg': True,
                'is_popular': True,
            },
            {
                'category': 'Lunch',
                'name': 'Tandoori Garlic Butter Naan',
                'description': 'Traditional refined flour leavened bread slapped on tandoor walls, brushed generously with minced garlic and melted butter.',
                'price': Decimal('60.00'),
                'image_url': 'https://images.unsplash.com/photo-1601050690597-df0568f70950?w=600&auto=format&fit=crop&q=80',
                'is_veg': True,
                'is_popular': False,
            },
            {
                'category': 'Lunch',
                'name': 'Delhi Style Chole Bhature',
                'description': 'Spiced Pindi chickpeas slow-cooked with aromatic dry spices, accompanied by two oversized puffy bhaturas, pickled onions, and chilies.',
                'price': Decimal('180.00'),
                'image_url': 'https://images.unsplash.com/photo-1626132647523-66f5bf380027?w=600&auto=format&fit=crop&q=80',
                'is_veg': True,
                'is_popular': True,
            },
            {
                'category': 'Lunch',
                'name': 'Maharaja Special Veg Thali',
                'description': 'The royal lunch feast: Shahi Paneer, Dal Makhani, Mixed Veg, Jeera Rice, 2 Butter Naans, Raita, Salad, and Gulab Jamun dessert.',
                'price': Decimal('399.00'),
                'image_url': 'https://images.unsplash.com/photo-1610057099443-fde8c4d50f91?w=600&auto=format&fit=crop&q=80',
                'is_veg': True,
                'is_popular': True,
            },

            # DINNER
            {
                'category': 'Dinner',
                'name': 'Smoky Charred Paneer Tikka',
                'description': 'Marinated cottage cheese cubes skewered with crisp onions and capsicum, roasted in our clay tandoor and served with mint chutney.',
                'price': Decimal('290.00'),
                'image_url': 'https://images.unsplash.com/photo-1567188040759-fb8a883dc6d8?w=600&auto=format&fit=crop&q=80',
                'is_veg': True,
                'is_popular': True,
            },
            {
                'category': 'Dinner',
                'name': 'Rustic Kadhai Paneer',
                'description': 'Fresh cottage cheese tossed in an iron wok with freshly pounded coriander seeds, dry red chilies, crunchy bell peppers, and onion gravy.',
                'price': Decimal('330.00'),
                'image_url': 'https://images.unsplash.com/photo-1631452180519-c014fe946bc7?w=600&auto=format&fit=crop&q=80',
                'is_veg': True,
                'is_popular': False,
            },
            {
                'category': 'Dinner',
                'name': 'Indo-Chinese Veg Manchurian',
                'description': 'Crispy minced vegetable dumplings tossed in a zesty, dark soya, garlic, scallion, and chili reduction with rich umami glaze.',
                'price': Decimal('260.00'),
                'image_url': 'https://images.unsplash.com/photo-1585032226651-759b368d7246?w=600&auto=format&fit=crop&q=80',
                'is_veg': True,
                'is_popular': False,
            },
            {
                'category': 'Dinner',
                'name': 'Schezwan Wok Fried Rice',
                'description': 'Wok-tossed jasmine rice loaded with finely diced vegetables, garlic crisps, and fiery house-made Sichuan pepper chili sauce.',
                'price': Decimal('240.00'),
                'image_url': 'https://images.unsplash.com/photo-1603133872878-684f208fb84b?w=600&auto=format&fit=crop&q=80',
                'is_veg': True,
                'is_popular': False,
            },
            {
                'category': 'Dinner',
                'name': 'Creamy Penne Alfredo Pasta',
                'description': 'Italian penne pasta enveloped in a luxurious parmesan cheese and butter garlic sauce with sautéed mushrooms, broccoli, and herbs.',
                'price': Decimal('280.00'),
                'image_url': 'https://images.unsplash.com/photo-1621996346565-e3d5d6281699?w=600&auto=format&fit=crop&q=80',
                'is_veg': True,
                'is_popular': False,
            },
            {
                'category': 'Dinner',
                'name': 'Temptation Grand Dinner Thali',
                'description': 'The ultimate evening extravaganza: Paneer Tikka, Kadhai Paneer, Dal Makhani, Peas Pulao, 2 Laccha Parathas, Raita, Papad, and Rasmalai.',
                'price': Decimal('450.00'),
                'image_url': 'https://images.unsplash.com/photo-1546833999-b9f581a1996d?w=600&auto=format&fit=crop&q=80',
                'is_veg': True,
                'is_popular': True,
            },
        ]

        for item in dishes_data:
            cat = category_objs[item['category']]
            food, created = Food.objects.get_or_create(
                name=item['name'],
                category=cat,
                defaults={
                    'description': item['description'],
                    'price': item['price'],
                    'image_url': item['image_url'],
                    'is_veg': item['is_veg'],
                    'is_available': True,
                    'is_popular': item['is_popular'],
                }
            )
            if created:
                self.stdout.write(f"Created dish: {food.name} (Rs. {food.price})")

        # 4. Gallery Images
        gallery_data = [
            {
                'title': 'Grand Dining Hall & Crystal Chandeliers',
                'category': 'Interior',
                'image_url': 'https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=800&auto=format&fit=crop&q=80',
            },
            {
                'title': 'Intimate Romantic Candlelight Booths',
                'category': 'Dining',
                'image_url': 'https://images.unsplash.com/photo-1550966871-3ed3cdb5ed0c?w=800&auto=format&fit=crop&q=80',
            },
            {
                'title': 'Royal Clay Oven Tandoori Cooking',
                'category': 'Chefs',
                'image_url': 'https://images.unsplash.com/photo-1600565193348-f74bd3c7ccdf?w=800&auto=format&fit=crop&q=80',
            },
            {
                'title': 'Artisanal Starter & Tikka Plating',
                'category': 'Food',
                'image_url': 'https://images.unsplash.com/photo-1567188040759-fb8a883dc6d8?w=800&auto=format&fit=crop&q=80',
            },
            {
                'title': 'Private Birthday & Celebration Setup',
                'category': 'Events',
                'image_url': 'https://images.unsplash.com/photo-1519671482749-fd09be7ccebf?w=800&auto=format&fit=crop&q=80',
            },
            {
                'title': 'Master Chef Precision Garnishing',
                'category': 'Chefs',
                'image_url': 'https://images.unsplash.com/photo-1577219491135-ce391730fb2c?w=800&auto=format&fit=crop&q=80',
            },
        ]

        for g in gallery_data:
            img, created = GalleryImage.objects.get_or_create(
                title=g['title'],
                category=g['category'],
                defaults={'image_url': g['image_url']}
            )
            if created:
                self.stdout.write(f"Added gallery image: {img.title}")

        self.stdout.write(self.style.SUCCESS("All TEMPTATION seed data successfully loaded!"))
