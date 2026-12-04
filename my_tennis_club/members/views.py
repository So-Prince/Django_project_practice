from django.shortcuts import render

from .models import Member


def members(request):
    """Render members in a predictable alphabetical order."""
    member_list = Member.objects.order_by("lastname", "firstname")
    return render(request, "all_members.html", {"mymembers": member_list})
