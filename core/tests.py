from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from menu.models import Category, Food
from core.models import GalleryImage
from cart.models import Cart, CartItem
from orders.models import Order, OrderItem
from reservations.models import Reservation
from contact.models import ContactMessage
from decimal import Decimal
import datetime

class TemptationFullFlowTests(TestCase):
    def setUp(self):
        self.client = Client()
        # Create test user
        self.user = User.objects.create_user(
            username='foodlover',
            email='foodlover@example.com',
            password='testpassword123',
            first_name='Rohan',
            last_name='Kapoor'
        )

        # Create Category & Food
        self.category_breakfast = Category.objects.create(name='Breakfast', icon='bi-sun')
        self.category_lunch = Category.objects.create(name='Lunch', icon='bi-brightness-high')
        
        self.food_dosa = Food.objects.create(
            name='Masala Dosa',
            category=self.category_breakfast,
            description='South Indian crispy dosa with potato masala',
            price=Decimal('160.00'),
            is_veg=True,
            is_available=True,
            is_popular=True
        )

        self.food_paneer = Food.objects.create(
            name='Shahi Paneer',
            category=self.category_lunch,
            description='Royal cottage cheese in cashew cream gravy',
            price=Decimal('320.00'),
            is_veg=True,
            is_available=True,
            is_popular=True
        )

    def test_pages_render_successfully(self):
        """Test that public pages return 200 OK status"""
        for url_name in ['home', 'menu', 'gallery', 'about', 'reservation', 'contact', 'login', 'register']:
            response = self.client.get(reverse(url_name))
            self.assertEqual(response.status_code, 200, f"Page {url_name} failed to render")

    def test_user_registration(self):
        """Test user registration form submission"""
        response = self.client.post(reverse('register'), {
            'full_name': 'Aarav Gupta',
            'username': 'aarav',
            'email': 'aarav@example.com',
            'password': 'strongpassword123',
            'confirm_password': 'strongpassword123',
        })
        self.assertRedirects(response, reverse('home'))
        self.assertTrue(User.objects.filter(username='aarav').exists())

    def test_unauthenticated_cart_redirects_to_login(self):
        """Test unauthenticated user is redirected to login when accessing cart or adding item"""
        response = self.client.get(reverse('cart'))
        self.assertEqual(response.status_code, 302)
        self.assertIn('/accounts/login/', response.url)

        response = self.client.get(reverse('add_to_cart', args=[self.food_dosa.id]))
        self.assertEqual(response.status_code, 302)
        self.assertIn('/accounts/login/', response.url)

    def test_authenticated_cart_flow(self):
        """Test adding food to cart, updating quantity, and calculations"""
        self.client.login(username='foodlover', password='testpassword123')

        # Add food to cart
        response = self.client.get(reverse('add_to_cart', args=[self.food_dosa.id]))
        cart = Cart.objects.get(user=self.user)
        self.assertEqual(cart.total_items, 1)
        self.assertEqual(cart.total_price, Decimal('160.00'))

        # Add second item
        self.client.get(reverse('add_to_cart', args=[self.food_paneer.id]))
        self.assertEqual(cart.total_items, 2)
        self.assertEqual(cart.total_price, Decimal('480.00'))

        # Increase quantity of Dosa
        item = CartItem.objects.get(cart=cart, food=self.food_dosa)
        self.client.get(reverse('update_cart_item', args=[item.id, 'increase']))
        item.refresh_from_db()
        self.assertEqual(item.quantity, 2)
        self.assertEqual(cart.total_price, Decimal('640.00'))

        # Decrease quantity of Dosa
        self.client.get(reverse('update_cart_item', args=[item.id, 'decrease']))
        item.refresh_from_db()
        self.assertEqual(item.quantity, 1)

        # Remove paneer item
        paneer_item = CartItem.objects.get(cart=cart, food=self.food_paneer)
        self.client.get(reverse('remove_from_cart', args=[paneer_item.id]))
        self.assertEqual(cart.items.count(), 1)

    def test_checkout_and_order_creation(self):
        """Test full checkout flow with COD payment"""
        self.client.login(username='foodlover', password='testpassword123')
        # Add to cart first
        self.client.get(reverse('add_to_cart', args=[self.food_paneer.id]))

        checkout_data = {
            'name': 'Rohan Kapoor',
            'phone': '9876543210',
            'email': 'foodlover@example.com',
            'address': 'B-14, Green Park Extension',
            'city': 'New Delhi',
            'pincode': '110016',
            'payment_method': 'COD'
        }
        response = self.client.post(reverse('checkout'), checkout_data)
        self.assertEqual(response.status_code, 302)
        
        # Verify Order was created
        order = Order.objects.filter(user=self.user).first()
        self.assertIsNotNone(order)
        self.assertTrue(order.order_id.startswith('TMP-'))
        self.assertEqual(order.payment_method, 'COD')
        self.assertEqual(order.payment_status, 'Pending')
        self.assertEqual(order.order_status, 'Preparing')
        self.assertEqual(order.items.count(), 1)
        self.assertEqual(order.items.first().food_name, 'Shahi Paneer')

        # Verify cart was emptied
        cart = Cart.objects.get(user=self.user)
        self.assertEqual(cart.items.count(), 0)

    def test_table_reservation(self):
        """Test submitting a table reservation"""
        tomorrow = datetime.date.today() + datetime.timedelta(days=1)
        res_data = {
            'name': 'Vikram Mehra',
            'email': 'vikram@example.com',
            'phone': '9988776655',
            'reservation_date': tomorrow.isoformat(),
            'reservation_time': '20:00',
            'number_of_guests': 4,
            'special_request': 'Corner table with candlelight'
        }
        response = self.client.post(reverse('reservation'), res_data)
        self.assertRedirects(response, reverse('reservation'))
        self.assertTrue(Reservation.objects.filter(email='vikram@example.com').exists())

    def test_contact_form_submission(self):
        """Test submitting contact message"""
        msg_data = {
            'name': 'Simran Kaur',
            'email': 'simran@example.com',
            'phone': '9811223344',
            'subject': 'Private Anniversary Party Booking',
            'message': 'We want to book the private dining hall for 25 people.'
        }
        response = self.client.post(reverse('contact'), msg_data)
        self.assertRedirects(response, reverse('contact'))
        self.assertTrue(ContactMessage.objects.filter(email='simran@example.com').exists())

    def test_image_urls_resolve_to_local_static_files(self):
        """Test Food and GalleryImage resolve local static images and handle missing media files."""
        gallery_item = GalleryImage.objects.create(
            title='Grand Dining Hall',
            category='Interior',
            image_url='https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=800&auto=format&fit=crop&q=80',
        )
        self.assertEqual(
            gallery_item.get_image_url(),
            '/static/images/gallery/photo-1517248135467-4c7edcad34c4.avif',
        )

        # Missing media file on disk should fall back cleanly to local static image
        gallery_item.image.name = 'gallery/deleted-file.jpg'
        self.assertEqual(
            gallery_item.get_image_url(),
            '/static/images/gallery/photo-1517248135467-4c7edcad34c4.avif',
        )

        dosa_with_url = Food.objects.create(
            name='Crispy Masala Dosa',
            category=self.category_breakfast,
            description='Crisp dosa',
            price=Decimal('160.00'),
            image_url='https://images.unsplash.com/photo-1668236543090-82eba5ee5976?w=600&auto=format&fit=crop&q=80',
        )
        self.assertEqual(
            dosa_with_url.get_image_url(),
            '/static/images/food/photo-1668236543090-82eba5ee5976.jpg',
        )

        # No image or image_url falls back to local static food fallback
        self.assertEqual(
            self.food_dosa.get_image_url(),
            '/static/images/food/photo-1546069901-ba9599a7e63c.jpg',
        )

    def test_form_number_and_field_validations(self):
        """Test validation on reservation, registration, checkout, and contact forms."""
        tomorrow = (datetime.date.today() + datetime.timedelta(days=1)).isoformat()

        # Reservation: invalid phone, guest count, and numeric name
        bad_res = self.client.post(reverse('reservation'), {
            'name': '12345',
            'email': 'vikram@example.com',
            'phone': '12345',
            'reservation_date': tomorrow,
            'reservation_time': '20:00',
            'number_of_guests': 25,
        })
        self.assertEqual(bad_res.status_code, 200)
        self.assertFalse(Reservation.objects.filter(email='vikram@example.com').exists())

        # Reservation: valid +91 formatted phone normalizes cleanly
        good_res = self.client.post(reverse('reservation'), {
            'name': 'Vikram Mehra',
            'email': 'vikram2@example.com',
            'phone': '+91 98765 43210',
            'reservation_date': tomorrow,
            'reservation_time': '20:00',
            'number_of_guests': 4,
        })
        self.assertRedirects(good_res, reverse('reservation'))
        self.assertEqual(Reservation.objects.get(email='vikram2@example.com').phone, '9876543210')

        # Registration: numeric full name, numeric username, short password rejected
        bad_reg = self.client.post(reverse('register'), {
            'full_name': '987654',
            'username': '123456',
            'email': 'bad@example.com',
            'password': '123',
            'confirm_password': '123',
        })
        self.assertEqual(bad_reg.status_code, 200)
        self.assertFalse(User.objects.filter(email='bad@example.com').exists())

        # Checkout: invalid phone and pincode rejected
        self.client.login(username='foodlover', password='testpassword123')
        self.client.get(reverse('add_to_cart', args=[self.food_paneer.id]))
        bad_checkout = self.client.post(reverse('checkout'), {
            'name': 'Rohan Kapoor',
            'phone': '12345abc',
            'email': 'foodlover@example.com',
            'address': 'B-14, Green Park Extension',
            'city': 'New Delhi',
            'pincode': '01234',
            'payment_method': 'COD',
        })
        self.assertEqual(bad_checkout.status_code, 200)
        self.assertEqual(Order.objects.filter(user=self.user).count(), 0)

        # Contact: invalid phone rejected, empty optional phone accepted
        bad_contact = self.client.post(reverse('contact'), {
            'name': 'Simran Kaur',
            'email': 'simran@example.com',
            'phone': 'not-a-number',
            'subject': 'Inquiry',
            'message': 'Hello team',
        })
        self.assertEqual(bad_contact.status_code, 200)
        self.assertFalse(ContactMessage.objects.filter(email='simran@example.com').exists())

        good_contact = self.client.post(reverse('contact'), {
            'name': 'Simran Kaur',
            'email': 'simran@example.com',
            'phone': '',
            'subject': 'Inquiry',
            'message': 'Hello team',
        })
        self.assertRedirects(good_contact, reverse('contact'))
        self.assertTrue(ContactMessage.objects.filter(email='simran@example.com').exists())
