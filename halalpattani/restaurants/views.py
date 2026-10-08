from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .models import Restaurant, Review


def home(request):
    query = request.GET.get('q', '').strip()

    restaurants = Restaurant.objects.all()

    if query:
        restaurants = restaurants.filter(
            Q(name__icontains=query)
            | Q(food_type__icontains=query)
            | Q(address__icontains=query)
        )

    context = {
        'restaurants': restaurants,
        'query': query,
    }

    return render(
        request,
        'restaurants/home.html',
        context
    )


def detail(request, pk):
    restaurant = get_object_or_404(
        Restaurant,
        pk=pk
    )

    reviews = restaurant.reviews.all().order_by('-created_at')
    review_count = reviews.count()
    star_rating = round(restaurant.average_rating)

    if request.method == 'POST':

        rating = request.POST.get('rating')
        comment = request.POST.get('comment', '').strip()

        if rating and comment:

            Review.objects.create(
                restaurant=restaurant,
                rating=int(rating),
                comment=comment,
            )

            return redirect(
                'restaurant_detail',
                pk=restaurant.pk
            )

    context = {
    'restaurant': restaurant,
    'reviews': reviews,
    'review_count': review_count,
    'star_rating': star_rating,
}

    return render(
        request,
        'restaurants/detail.html',
        context
    )