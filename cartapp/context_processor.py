from django.db.models import Sum

from .models import cartbasic, cartdetails


def count(request):
    # Context processors must always return a dict.
    if request.path.startswith('/admin'):
        return {}

    cart_id = request.session.session_key
    if not cart_id:
        return {'itc': 0}

    try:
        ct = cartbasic.objects.get(cart_id=cart_id)
    except cartbasic.DoesNotExist:
        return {'itc': 0}

    item_count = (
        cartdetails.objects.filter(cart=ct, active=True)
        .aggregate(total=Sum('quantity'))
        .get('total')
        or 0
    )
    return {'itc': item_count}
