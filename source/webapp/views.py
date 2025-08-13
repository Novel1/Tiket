from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import TravelEntryForm
from .models import TravelEntry


@login_required
def add_travel(request):
    if request.method == "POST":
        form = TravelEntryForm(request.POST, request.FILES)
        if form.is_valid():
            travel = form.save(commit=False)
            travel.user = request.user
            travel.save()
            return redirect('travel_list')
    else:
        form = TravelEntryForm()
    return render(request, 'add_travel.html', {'form': form})


def index(request):
    return render(request, 'index.html')

@login_required
def travel_list(request):
    travels = request.user.travel_entries.all()
    return render(request, "travel_list.html", {"travels": travels})


@login_required
def others_travel_list(request):
    travels = TravelEntry.objects.exclude(user=request.user).order_by('-created_at')
    return render(request, "others_travel_list.html", {"travels": travels})