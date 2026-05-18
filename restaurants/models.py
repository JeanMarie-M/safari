"""
Restaurants App Models
Nearby restaurant recommendations
"""

from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Restaurant(models.Model):
    """
    Restaurant information for recommendations near venues
    """

    CUISINE_TYPE_CHOICES = (
        ('ITALIAN', 'Italian'),
        ('INDIAN', 'Indian'),
        ('MEXICAN', 'Mexican'),
        ('CHINESE', 'Chinese'),
        ('JAPANESE', 'Japanese'),
        ('AMERICAN', 'American'),
        ('VEGETARIAN', 'Vegetarian'),
        ('VEGAN', 'Vegan'),
        ('FUSION', 'Fusion'),
        ('OTHER', 'Other'),
    )

    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    cuisine_type = models.CharField(
        max_length=50,
        choices=CUISINE_TYPE_CHOICES,
        default='OTHER'
    )
    
    # Location
    address = models.CharField(max_length=255)
    latitude = models.DecimalField(max_digits=9, decimal_places=6)
    longitude = models.DecimalField(max_digits=9, decimal_places=6)
    city = models.CharField(max_length=100)
    
    # Contact
    phone = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    website = models.URLField(blank=True, null=True)
    
    # Pricing
    average_price_per_person = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        help_text='Average meal price per person'
    )
    
    # Details
    rating = models.DecimalField(
        max_digits=3,
        decimal_places=2,
        validators=[MinValueValidator(0), MaxValueValidator(5)],
        default=0
    )
    number_of_ratings = models.PositiveIntegerField(default=0)
    opening_time = models.TimeField(null=True, blank=True)
    closing_time = models.TimeField(null=True, blank=True)
    is_open = models.BooleanField(default=True)
    
    # Services
    has_delivery = models.BooleanField(default=False)
    has_reservations = models.BooleanField(default=True)
    accepts_credit_cards = models.BooleanField(default=True)
    has_vegetarian_options = models.BooleanField(default=False)
    
    # Internal
    external_id = models.CharField(max_length=255, blank=True)
    source = models.CharField(max_length=50, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Restaurant'
        verbose_name_plural = 'Restaurants'
        ordering = ['-rating', 'name']
        indexes = [
            models.Index(fields=['city', 'cuisine_type']),
            models.Index(fields=['rating']),
        ]

    def __str__(self):
        return f"{self.name} ({self.city})"

    @property
    def full_address(self):
        return f"{self.address}, {self.city}"


class FavouriteVenue(models.Model):
    """
    Track user favorite venues
    """

    user = models.ForeignKey(
        'accounts.CustomUser',
        on_delete=models.CASCADE,
        related_name='favourite_venues'
    )
    venue = models.ForeignKey(
        'venues.Venue',
        on_delete=models.CASCADE,
        related_name='favourited_by'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Favourite Venue'
        verbose_name_plural = 'Favourite Venues'
        unique_together = ['user', 'venue']
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user']),
        ]

    def __str__(self):
        return f"{self.user.email} - {self.venue.name}"
