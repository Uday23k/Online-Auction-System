from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from .import views


urlpatterns = [
					path('',views.home,name="home"),
					path('login/',views.login,name="login"),
					path('registeration/',views.registeration,name="registeration"),
					path('Auctions/',views.Auctions,name="Auctions"),
					path('profile/',views.profile,name="profile"),
					path('base/',views.base,name="base"),
					path('My_Application/',views.My_Application,name="My_Application"),
					path('My_Auctions/',views.My_Auctions,name="My_Auctions"),
					path('change_password/',views.change_password,name="change_password"),
					path('Logout/',views.Logout,name="Logout"),
					path('Add_Products/',views.Add_Products,name="Add_Products"),
					path('update_item/',views.update_item,name="update_item"),
					path('delete_product/',views.delete_product,name="delete_product"),
					path('view_auction_details/<int:id>',views.view_auction_details,name = "view_auction_details"),
					path('add_bid/',views.add_bid, name='add_bid'),
					path('Give_Feedback/',views.Give_Feedback, name='Give_Feedback'),
					path('view_bids/<int:product_id>/',views.view_bids, name='view_bids'),
					path('select_winner/<int:product_id>/', views.select_winner, name='select_winner'),

				
					
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)