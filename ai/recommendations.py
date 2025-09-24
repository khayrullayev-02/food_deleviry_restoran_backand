def get_recommendations(user_id):
    # Placeholder: recommend popular items
    popular = MenuItem.objects.order_by('-price')[:5]
    return [item.name for item in popular]