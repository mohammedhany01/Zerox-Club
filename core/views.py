from django.http import JsonResponse
from .models import Members, Coaches, Sports, Subscriptions, Bookings


def members_list(request):
    members = Members.objects.all()
    data = []

    for i in members:
        data.append({
            "id": i.id,
            "name": i.name,
            "age": i.age,
            "phone": i.phone,
            "email": i.email,
            "join_date": i.join_date
        })

    return JsonResponse(data, safe=False)


def coaches_list(request):
    coaches = Coaches.objects.all()
    data = []

    for i in coaches:
        data.append({
            "id": i.id,
            "name": i.name,
            "age": i.age,
            "phone": i.phone,
            "email": i.email,
            "salary": i.salary,
            "sport": i.sport
        })

    return JsonResponse(data, safe=False)


def sports_list(request):
    sports = Sports.objects.all()
    data = []

    for i in sports:
        data.append({
            "id": i.id,
            "name": i.name,
            "description": i.description
        })

    return JsonResponse(data, safe=False)


def subscriptions_list(request):
    subscriptions = Subscriptions.objects.all()
    data = []

    for i in subscriptions:
        data.append({
            "id": i.id,
            "member": i.member.name,
            "start_date": i.start_date,
            "end_date": i.end_date,
            "price": i.price,
            "is_active": i.is_active
        })

    return JsonResponse(data, safe=False)


def bookings_list(request):
    bookings = Bookings.objects.all()
    data = []

    for i in bookings:
        data.append({
            "id": i.id,
            "member": i.member.name,
            "coach": i.coach.name,
            "sport": i.sport.name,
            "date": i.date,
            "time": i.time
        })

    return JsonResponse(data, safe=False)
