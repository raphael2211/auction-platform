from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from apps.vehicles.forms import VehicleForm
from .forms import AuctionForm

@login_required
def create_listing(request):
    if request.method == 'POST':
        vehicle_form = VehicleForm(request.POST, request.FILES)
        auction_form = AuctionForm(request.POST)
        if vehicle_form.is_valid() and auction_form.is_valid():
            vehicle = vehicle_form.save(commit=False)
            vehicle.owner = request.user
            vehicle.save()
            auction = auction_form.save(commit=False)
            auction.vehicle = vehicle
            auction.seller = request.user
            auction.current_price = auction.starting_price
            auction.save()
            messages.success(request, 'Your listing has been submitted for approval.')
            return redirect('auction_detail', pk=auction.pk)
    else:
        vehicle_form = VehicleForm()
        auction_form = AuctionForm()
    return render(request, 'auctions/create_listing.html', {
        'vehicle_form': vehicle_form,
        'auction_form': auction_form,
    })