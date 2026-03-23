from django.contrib import admin
from .models import Auction

@admin.register(Auction)
class AuctionAdmin(admin.ModelAdmin):
    list_display = ['title', 'seller', 'status', 'is_approved', 'start_time', 'end_time']
    list_filter = ['status', 'is_approved', 'auction_type']
    actions = ['approve_auctions']

    def approve_auctions(self, request, queryset):
        queryset.update(is_approved=True, status='approved')
    approve_auctions.short_description = "Approve selected auctions"