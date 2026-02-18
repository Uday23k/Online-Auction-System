from django.shortcuts import render, redirect
from .models import *
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from decimal import Decimal
from django.contrib.sessions.models import Session
from django.db.models import Max
from django.utils import timezone
def home(request):
    current_datetime = timezone.now()
    user_feedback = Feedback.objects.all()

    

    
    # Filter ongoing auctions (start_time is in the past, end_time is in the future)
    ongoing_auctions = Auction.objects.filter(start_time__lte=current_datetime, end_time__gte=current_datetime)
    return render(request, 'home.html', {'ongoing_auctions':ongoing_auctions,'user_feedback':user_feedback})

def login(request):
    if request.method == "POST":
        C_name = request.POST['uname']
        C_password = request.POST['pwds']
        if User.objects.filter(username=C_name, password=C_password).exists():
            user_data = User.objects.all().filter(username=C_name, password=C_password)
            messages.info(request, 'logged in')
            request.session['UserId'] = user_data[0].id
            request.session['type_id'] = 'User'
            request.session['UserType'] = C_name
            request.session['login'] = "Yes"
            return redirect("/")
        else:
            messages.info(request, 'Please Register')
            return redirect("/registeration")
    else:
        return render(request, 'login.html')








def registeration(request):
    if request.method == "POST":
        first_name = request.POST['fname']
        last_name = request.POST['lname']
        contact_number = request.POST['phone']
        email = request.POST['Eid']
        username = request.POST['uname']
        password = request.POST['pwd']

        if User.objects.filter(email=email, username=username).exists():
            existing_user = User.objects.get(email=email, username=username)
            messages.error(request, f'User with email {existing_user.email} and username {existing_user.username} already exists. Please login.')
            return render(request, 'registeration.html', {})
        else:
            user_data = User(
                first_name=first_name,
                last_name=last_name,
                contact_number=contact_number,
                email=email,
                username=username,
                password=password
            )
            user_data.save()
            messages.info(request, 'Registered successfully. Please login.')
            return render(request, 'registeration.html', {})
    else:
        return render(request, 'registeration.html', {})

def Auctions(request):
    current_datetime = timezone.now()

    # Filter ongoing auctions (start_time is in the past, end_time is in the future)
    ongoing_auctions = Auction.objects.filter(start_time__lte=current_datetime, end_time__gte=current_datetime)

    # Filter upcoming auctions (start_time is in the future)
    upcoming_auctions = Auction.objects.filter(start_time__gt=current_datetime)

    # Filter previous auctions (end_time is in the past)
    previous_auctions = Auction.objects.filter(end_time__lt=current_datetime)

    # Include winner information for previous auctions
    previous_auctions_with_winner = []
    for auction in previous_auctions:
        winner_info = None
        try:
            winner = Winner.objects.get(auction=auction)
            winner_info = {
                'winner_username': winner.user.username,
                'winning_amount': winner.winning_amount,
            }
        except Winner.DoesNotExist:
            pass

        previous_auctions_with_winner.append({
            'auction': auction,
            'winner_info': winner_info,
        })

    return render(request, 'auctions.html', {
        'ongoing_auctions': ongoing_auctions,
        'upcoming_auctions': upcoming_auctions,
        'previous_auctions': previous_auctions_with_winner,
    })
def profile(request):
    if request.method == 'POST':
        user_id = request.POST.get('user_id')
        first_name = request.POST.get('fname')
        last_name = request.POST.get('lname')
        email = request.POST.get('email')
        contact_number = request.POST.get('contact_number')
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Assuming you have a User model with these fields
        user_data = User.objects.get(id=user_id)  # Use get() to retrieve a single user instance
        user_data.first_name = first_name
        user_data.last_name = last_name
        user_data.email = email
        user_data.contact_number = contact_number
        user_data.username = username
        user_data.password = password # Use set_password to hash the password
        user_data.save()

        messages.success(request, 'Profile updated successfully')

        user_id = request.session['UserId']
        data = User.objects.all().filter(id=user_id)
        return render(request, 'profile.html', {'data': data})

    else:
        user_id = request.session['UserId']
        data = User.objects.all().filter(id=user_id)
        return render(request, 'profile.html', {'data': data})


def base(request):
    return render(request, 'base.html')


def My_Application(request):
    # Assuming you have a User model in your app
    seller_id = request.session['UserId']

    # Retrieve bids associated with the current user
    user_bids = Bid.objects.filter(user=seller_id)

    return render(request, 'my_application.html', {'user_bids': user_bids})


def My_Auctions(request):
    seller_id = request.session['UserId']
    data = Auction.objects.all().filter(seller = seller_id)
    
    return render(request, 'my_auctions.html', {'data':data})



def change_password(request):
    if request.method == "POST":
        userid = request.session['UserId']
        password = request.POST['new_password']
        confirm = request.POST['confirm_password']
        if password != confirm:
            messages.info(request,"Passwords dont match")
        else:
            User.objects.filter(id=userid).update(password=confirm)
            messages.info(request,"Password Changed")
        return redirect('/change_password/')
    else:
        userid = request.session['UserId']
        details = User.objects.filter(id=userid)
        return render(request,"change_password.html",{'details':details})

def Logout(request):
    Session.objects.all().delete()
    return redirect('home')


def Add_Products(request):
    if request.method == "POST":
        auction_id = request.POST['auction_id']
        name = request.POST['name']
        category = request.POST['category']
        description = request.POST['description']
        start_time = request.POST['start_time']
        end_time = request.POST['end_time']
        minimum_bid = request.POST['minimum_bid']
        image = request.FILES['image']
        seller_id = request.session['UserId'] 
        seller = User.objects.get(pk=seller_id)


       

        # Create a new product instance
        product = Auction(
            seller = seller,
            id=auction_id,
            name=name,
            category=category,
            description=description,
            start_time = start_time,
            end_time = end_time,
            
            minimum_bid=minimum_bid,
            image=image
            # Add other fields as needed
        )
        product.save()

        messages.success(request, 'Product added successfully!')
        return redirect('/My_Auctions/')
        
    else:
        max_id = Auction.objects.aggregate(Max('id'))['id__max']
        if max_id is not None:
            next_auction_id = max_id + 1
        else:
            next_auction_id = 1
        print(next_auction_id)
        return render(request, 'Add_Products.html', {'next_auction_id':next_auction_id})






'''start_time=start_time,
            end_time=end_time,'''





def update_item(request):
    if request.method == "POST":
        seller_id = request.session['UserId']
        product_id = request.POST['updatemodalId']
        start_time_str = request.POST['start_time']
        end_time_str = request.POST['end_time']
        description = request.POST['description']
        name = request.POST['name']
        category = request.POST['category']
        minimum_bid = request.POST['minimum_bid']

        

        # Check if an image is uploaded
        if 'item_image' in request.FILES:
            image = request.FILES['item_image']

            # Assuming you have a User model with these fields
            prod_data = Auction.objects.get(id=product_id, seller=seller_id)
            prod_data.image = image
            prod_data.name = name
            prod_data.category = category
            prod_data.minimum_bid = minimum_bid
            prod_data.description = description
            prod_data.save()
        else:
            # If no image is uploaded, keep the existing image
            prod_data = Auction.objects.get(id=product_id, seller=seller_id)
            prod_data.name = name
            prod_data.category = category
            prod_data.minimum_bid = minimum_bid
            prod_data.description = description
            prod_data.save()

        
        

        messages.success(request, 'Product updated successfully')

        data = Auction.objects.all().filter(id=product_id, seller=seller_id)
        return render(request, 'My_Auctions.html', {'data': data})
    else:
        user_id = request.session['UserId']
        data = Auction.objects.all().filter(seller=user_id)
        return render(request, 'My_Auctions.html', {'data': data})


def delete_product(request):
    
    if request.method == "POST":
        Test_id = request.POST['id']
        print(Test_id)
        test = Auction.objects.filter(id = Test_id)
        test.delete()
        messages.success(request, 'Product has been deleted successfully.')
        return redirect('/My_Auctions/')
    else:
        return redirect('/My_Auctions/')


from django.shortcuts import render, get_object_or_404
from .models import Auction

def view_auction_details(request, id):
    auction = get_object_or_404(Auction, id=id)
    user = request.session['UserId'] 
    data = Bid.objects.all().filter(user = user,auction = auction)
    print(data)
    my_product = Auction.objects.all().filter(seller = user,id = id )
    print(my_product)
    # Get the current date and time
    current_datetime = timezone.now()

    # Check if the auction is upcoming, ongoing, or ended
    if current_datetime < auction.start_time:
        status = "Upcoming"
    elif auction.start_time <= current_datetime <= auction.end_time:
        status = "Ongoing"
    else:
        status = "Ended"
    return render(request, 'view_auction_details.html', {'auction': auction, 'data': data, 'my_product': my_product, 'status': status})


    
    


def add_bid(request):
    if request.method == 'POST':
        auction_id = request.POST.get('auction_id')
        bid_amount = request.POST.get('bid_amount')

        # Validate and process the bid amount (you may want to add more validation)
        try:
            bid_amount = float(bid_amount)
        except ValueError:
            # Handle invalid input (non-numeric bid amount)
            return redirect('view_auction_details', id=auction_id)

        # Get the current user (assuming you have a User model in your app)
        user = request.session['UserId'] 
        user = User.objects.get(pk=user)
        

        # Save the bid with user information
        auction = Auction.objects.get(id=auction_id)
        bid = Bid(auction=auction, user=user, amount=bid_amount, bid_time=timezone.now(), status='Pending')
        bid.save()

        # Update the auction model with the latest bid information
        auction.current_bid = bid_amount
        auction.save()

        # Redirect to the auction details page
        return redirect('view_auction_details', id=auction_id)

    # If the request is not POST, handle it accordingly (e.g., show an error page)
    return redirect('home') 



def Give_Feedback(request):
    if request.method == 'POST':
        feedback_text = request.POST.get('query', '')
        user = request.session['UserId'] 
        user = request.session['UserId'] 
        user = User.objects.get(pk=user)
        if feedback_text:
            # Save feedback to the database
            Feedback.objects.create(user=user, Feedback_text=feedback_text)
            return render(request, 'Give_Feedback.html', {'feedback': 'Feedback submitted successfully!'})
        else:
            return render(request, 'Give_Feedback.html', {'feedback': 'Please provide feedback before submitting.'})
    else:
        return render(request, 'Give_Feedback.html')


def view_bids(request, product_id):
    product = get_object_or_404(Auction, id=product_id)
    bids = Bid.objects.filter(auction=product)
    win_user = Winner.objects.filter(auction=product).first()
    print(win_user)
    
    return render(request, 'view_bids.html', {'product': product, 'bids': bids,'win_user':win_user})

def select_winner(request, product_id):
    product = get_object_or_404(Auction, id=product_id)

    if request.method == 'POST':
        bid_id = request.POST.get('bid_id', None)
        if bid_id:
            selected_bid = get_object_or_404(Bid, id=bid_id)

            # Create a Winner entry
            Winner.objects.create(
                auction=product,
                user=selected_bid.user,
                bid=selected_bid,
                winning_amount=selected_bid.amount,
                status='Confirmed'  # Change to 'Confirmed' or 'Pending' based on your needs
            )

            # Update the bid's status
            selected_bid.status = 'Won'
            selected_bid.save()

            # Update the product's winner
            product.winner = selected_bid.user
            product.save()

            # You can perform additional actions or redirect to another page

    return redirect('view_bids', product_id=product_id)  # Redirect to the view_bids page for the selected product