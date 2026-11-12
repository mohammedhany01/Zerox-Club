from django.db import models


class Members(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    phone = models.CharField(max_length=15, unique=True)
    email = models.EmailField(unique=True)
    join_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name


class Coaches(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    phone = models.CharField(max_length=15, unique=True)
    email = models.EmailField(unique=True)
    salary = models.PositiveIntegerField()
    sport = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Sports(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Subscriptions(models.Model):
    member = models.ForeignKey(Members, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()
    price = models.PositiveIntegerField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.member.name


class Bookings(models.Model):
    member = models.ForeignKey(Members, on_delete=models.CASCADE)
    coach = models.ForeignKey(Coaches, on_delete=models.CASCADE)
    sport = models.ForeignKey(Sports, on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()

    def __str__(self):
        return f"{self.member.name} - {self.sport.name}"
