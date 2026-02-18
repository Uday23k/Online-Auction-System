from django.db import models

class User(models.Model):
    username = models.CharField(max_length=255, unique=True, default=None, null=True)
    password = models.CharField(max_length=255, default=None, null=True)
    first_name = models.CharField(max_length=255, default=None, null=True)
    last_name = models.CharField(max_length=255, default=None, null=True)
    email = models.EmailField(unique=True, default=None, null=True)
    contact_number = models.CharField(max_length=255, default=None, null=True)

    class Meta:
        db_table = 'User'


class Auction(models.Model):
    image = models.ImageField(upload_to='product_images/', null=True, blank=True)
    start_time = models.DateTimeField(default=None, null=True)
    end_time = models.DateTimeField(default=None, null=True)
    seller = models.ForeignKey(User, on_delete=models.CASCADE, default=None, null=True)
    description = models.TextField(default=None, null=True)
    name = models.CharField(max_length=255, default=None, null=True)
    category = models.CharField(max_length=255, default=None, null=True)
    minimum_bid = models.CharField(max_length=255, default=None, null=True)
    status = models.CharField(max_length=20, choices=[('Active', 'Active'), ('Inactive', 'Inactive')], default='Active', null=True)

    class Meta:
        db_table = 'Auction'

class Bid(models.Model):
    auction = models.ForeignKey(Auction, on_delete=models.CASCADE, default=None, null=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, default=None, null=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, null=True)
    bid_time = models.DateTimeField(default=None, null=True)
    status = models.CharField(max_length=20, choices=[('Pending', 'Pending'), ('Won', 'Won'), ('Lost', 'Lost')], default='Pending', null=True)

    class Meta:
        db_table = 'Bid'


class Winner(models.Model):
    auction = models.ForeignKey(Auction, on_delete=models.CASCADE, default=None, null=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, default=None, null=True)
    bid = models.ForeignKey(Bid, on_delete=models.CASCADE, default=None, null=True)
    winning_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, null=True)
    status = models.CharField(max_length=20, choices=[('Pending', 'Pending'), ('Confirmed', 'Confirmed')], default='Pending', null=True)

    class Meta:
        db_table = 'Winner'


class Feedback(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, default=None, null=True)
    Feedback_text = models.CharField(max_length=255, default=None, null=True)

    class Meta:
        db_table = 'Feedback'


