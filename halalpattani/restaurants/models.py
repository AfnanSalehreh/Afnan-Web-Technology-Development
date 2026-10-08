from django.db import models


class Restaurant(models.Model):
    PRICE_CHOICES = [
        (1, 'ประหยัด'),
        (2, 'ปานกลาง'),
        (3, 'ค่อนข้างสูง'),
    ]

    name = models.CharField(
        'ชื่อร้าน',
        max_length=200
    )

    description = models.TextField(
        'รายละเอียด',
        blank=True
    )

    food_type = models.CharField(
        'ประเภทอาหาร',
        max_length=100
    )

    price_range = models.PositiveSmallIntegerField(
        'ช่วงราคา',
        choices=PRICE_CHOICES,
        default=1
    )

    address = models.CharField(
        'ที่อยู่',
        max_length=300
    )

    latitude = models.FloatField(
        null=True,
        blank=True
    )

    longitude = models.FloatField(
        null=True,
        blank=True
    )

    halal_verified = models.BooleanField(
        'ยืนยันฮาลาลแล้ว',
        default=False
    )

    image = models.ImageField(
        'รูปร้าน',
        upload_to='restaurants/',
        blank=True
    )

    def __str__(self):
        return self.name

    @property
    def average_rating(self):
        reviews = self.reviews.all()

        if not reviews.exists():
            return 0

        total = sum(
            review.rating
            for review in reviews
        )

        return round(
            total / reviews.count(),
            1
        )


class Review(models.Model):
    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE,
        related_name='reviews'
    )

    rating = models.PositiveSmallIntegerField(
        'คะแนน (1-5)'
    )

    comment = models.TextField(
        'ความคิดเห็น'
    )

    sentiment = models.CharField(
        'ความรู้สึก',
        max_length=10,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f'{self.restaurant.name} - {self.rating} ดาว'