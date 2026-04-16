from django.shortcuts import render,redirect,get_object_or_404
from .models import *
from django.contrib.auth import authenticate
from django.contrib import messages
# Create your views here.
def index(request):
    return render(request,'index.html')



def login(request):
    if request.method == "POST":
        email = request.POST['email']
        password = request.POST['password']

        user = authenticate(username=email, password=password)

        if user:
            request.session['uid'] = user.id
            if user.usertype == 'admin':
                messages.success(request, 'Welcome Admin')
                return redirect('/adminHome')

            elif user.usertype == 'User':
                messages.success(request, 'Welcome User')
                return redirect('/userHome')

            elif user.usertype == 'Owner':
                messages.success(request, 'Welcome Owner')
                return redirect('/evOwnerHome')

        else:
            # Check if user exists but is blocked
            check_user = Login.objects.filter(username=email).first()
            if check_user and not check_user.is_active:
                if check_user.usertype == 'Owner':
                    messages.error(request, 'The owner is block by the admin')
                else:
                    messages.error(request, 'Your account is blocked by the admin')
            else:
                messages.error(request, 'Invalid credentials')

    return render(request, 'login.html')


# admin
# def admin(request):
#     adm=Login.objects.create_user(username='admin',view_password='admin',password='admin',usertype="admin")
#     adm.save()
#     return redirect('/')


def userRegister(request):
    if request.POST:
        firstName = request.POST['firstName']
        lastName = request.POST['lastName']
        email = request.POST['email']
        phone = request.POST['phone']
        place = request.POST['place']
        password = request.POST['password']

        log = Login.objects.create_user(
            username=email,
            password=password,
            view_password=password,
            is_active=1,
            usertype='User')
        log.save()
        reguser = User.objects.create(
            loginId=log,
            firstName=firstName,
            lastName=lastName,
            email=email,
            phone=phone,
            place=place, 
            )
        reguser.save()
        messages.success(request, "Registration Successfull ")
        return redirect('/login')
    return render(request, 'user_register.html')


def ownerRegister(request):
    if request.POST:
        firstName = request.POST['firstName']
        lastName = request.POST['lastName']
        email = request.POST['email']
        phone = request.POST['phone']
        place = request.POST['place']
        image = request.FILES["image"]
        password = request.POST['password']

        log = Login.objects.create_user(
            username=email,
            password=password,
            view_password=password,
            is_active=0,
            usertype='Owner')
        log.save()
        reguser = Owner.objects.create(
            loginId=log,
            firstName=firstName,
            lastName=lastName,
            email=email,
            phone=phone,
            place=place,
            image=image, 
            )
        reguser.save()
        messages.success(request, "Registration Successfull ")
        return redirect('/login')
    return render(request, 'owner_register.html')

#admin####

def adminHome(request):
    return render(request,'Admin/adminHome.html')

def owners(request):
    data=Owner.objects.all()
    return render(request,'Admin/owners.html',{'data':data})


def ApproveOwner(request):
    id = request.GET.get('id')
    print(id,'kk')
    Owner.objects.filter(loginId__id=id).update(status="APPROVED")
    Login.objects.filter(id=id).update(is_active=1)
    messages.success(request, "Owner has been approved")
    return redirect('/owners')

def deleteOwner(request):
    id = request.GET.get('id')
    owner = Owner.objects.filter(id=id).first()
    if owner:
        owner.loginId.delete()
        messages.success(request, "Owner application rejected and deleted.")
    else:
        messages.error(request, "Owner not found.")
    return redirect('/owners')

def deleteUser(request):
    id = request.GET.get('id')
    user = User.objects.filter(id=id).first()
    if user:
        user.loginId.delete()
        messages.success(request, "User account deleted successfully.")
    else:
        messages.error(request, "User not found.")
    return redirect('/users')

def users(request):
    data=User.objects.all()
    return render(request,'Admin/users.html',{'data':data})


def viewfeedback(request):
    uid = request.session.get("uid")
    if not uid:
        return redirect('/login')
    
    # Check if user is admin
    user = Login.objects.get(id=uid)
    if user.usertype != 'admin':
        messages.error(request, "Unauthorized access.")
        return redirect('/login')

    data = Feedback.objects.all()
    return render(request, 'Admin/viewfeedback.html', {'data': data})

def user_details(request, id):
    user = get_object_or_404(User, id=id)
    return render(request, 'Admin/user_details.html', {'user': user})

def block_user(request, id):
    user = get_object_or_404(User, id=id)
    user.loginId.is_active = 0
    user.loginId.save()
    messages.success(request, f"User {user.firstName} has been blocked.")
    return redirect('/users')

def unblock_user(request, id):
    user = get_object_or_404(User, id=id)
    user.loginId.is_active = 1
    user.loginId.save()
    messages.success(request, f"User {user.firstName} has been unblocked.")
    return redirect('/users')

def owner_details(request, id):
    owner = get_object_or_404(Owner, id=id)
    return render(request, 'Admin/owner_details.html', {'owner': owner})

def block_owner(request, id):
    owner = get_object_or_404(Owner, id=id)
    owner.loginId.is_active = 0
    owner.loginId.save()
    messages.success(request, f"Owner {owner.firstName} has been blocked.")
    return redirect('/owners')

def unblock_owner(request, id):
    owner = get_object_or_404(Owner, id=id)
    owner.loginId.is_active = 1
    owner.loginId.save()
    messages.success(request, f"Owner {owner.firstName} has been unblocked.")
    return redirect('/owners')

##USER##

def userHome(request):
    return render(request,'User/userHome.html')

def userviewStation(request):
    data=Station.objects.all()
    return render(request,'User/userviewStation.html',{'data':data})

from datetime import datetime, timedelta 
def bookStation(request):
    if request.method == "POST":
        user_id = request.session.get('uid')  
        user = User.objects.get(loginId=user_id)
        station_id = request.POST.get('station_id')
        date = request.POST.get('date')
        start_time = request.POST.get('start_time')
        end_time = request.POST.get('end_time')

        station = Station.objects.get(id=station_id)
        start_time_obj = datetime.strptime(start_time, "%H:%M").time()
        end_time_obj = datetime.strptime(end_time, "%H:%M").time()

        conflicting_bookings = Booking.objects.filter(
            station=station,
            date=date,
            start_time__lt=end_time_obj,
            end_time__gt=start_time_obj
        )

        if conflicting_bookings.exists():
            messages.error(request, "This station is already booked for the selected time slot.")
            return redirect('/userViewStation/')

        # **Calculate total price**
        station_price_per_hour = float(station.price)  # Ensure it's numeric
        start_time_delta = timedelta(hours=start_time_obj.hour, minutes=start_time_obj.minute)
        end_time_delta = timedelta(hours=end_time_obj.hour, minutes=end_time_obj.minute)
        hours_booked = (end_time_delta - start_time_delta).total_seconds() / 3600  # Convert seconds to hours

        total_price = round(hours_booked * station_price_per_hour, 2)  # Round for better readability

        # **Create Booking**
        booking = Booking.objects.create(
            user=user,
            station=station,
            date=date,owner=station.owner,
            start_time=start_time_obj,
            end_time=end_time_obj,
            total_price=total_price  # Save calculated price
        )
        booking.save()

        messages.success(request, f"Booking successful! Total Price:₹{total_price}")
        return redirect('/view/')

    stations = Station.objects.all()
    return render(request, 'User/bookStation.html', {'stations': stations})


def view(request):
    if request.method == "GET":
        location = request.GET.get('location', '')
        stations = Station.objects.filter(location__icontains=location)
    return render(request, 'User/view.html', {'stations': stations})
 
def bookview(request):
    uid=request.session.get("uid")
    user=User.objects.get(loginId=uid)
    data=Booking.objects.filter(user=user)
    return render(request,'User/bookview.html',{'data':data})

def paidview(request):
    uid=request.session.get("uid")
    user=User.objects.get(loginId=uid)
    data=Booking.objects.filter(user=user)
    return render(request,'User/paidview.html',{'data':data})

def make_payment(request):
    id = request.GET.get("id")
    total_price = request.GET.get("total_price")
    print(total_price, "///////////////////")

    if request.method == "POST":
        booking = Booking.objects.get(id=request.GET['booking_id'])
        booking.status = "paid"
        booking.save()
        return redirect('/paidview/')

    return render(request, 'User/make_payment.html', {'id': id, 'total_price': total_price})



def give_feedback(request, booking_id):
    user = User.objects.get(loginId=request.session['uid'])
    booking = get_object_or_404(Booking, id=booking_id)
    station = booking.station

    existing_feedback = Feedback.objects.filter(user=user, booking=booking).first()

    if existing_feedback:
        messages.info(request, "You have already provided feedback for this booking.")
        return redirect('/my_feedbacks')

    if request.method == "POST":
        feedback_text = request.POST.get('feedback')
        Feedback.objects.create(
            user=user, 
            station=station, 
            booking=booking, 
            feedback=feedback_text
        )
        messages.success(request, "Thank you for your feedback!")
        return redirect('/my_feedbacks')

    return render(request, 'User/give_feedback.html', {'booking': booking})

def my_feedbacks(request):
    uid = request.session.get("uid")
    user = User.objects.get(loginId=uid)
    data = Feedback.objects.filter(user=user)
    return render(request, 'User/my_feedbacks.html', {'data': data})

def edit_feedback(request, feedback_id):
    feedback = get_object_or_404(Feedback, id=feedback_id)
    if feedback.user.loginId.id != request.session.get('uid'):
        messages.error(request, "Access Denied")
        return redirect('/my_feedbacks')
    
    if request.method == "POST":
        feedback.feedback = request.POST.get('feedback')
        feedback.save()
        messages.success(request, "Feedback updated.")
        return redirect('/my_feedbacks')
    
    return render(request, 'User/give_feedback.html', {'feedback': feedback, 'edit_mode': True})

def delete_feedback(request, feedback_id):
    feedback = get_object_or_404(Feedback, id=feedback_id)
    if feedback.user.loginId.id != request.session.get('uid'):
        messages.error(request, "Access Denied")
    else:
        feedback.delete()
        messages.success(request, "Feedback deleted.")
    return redirect('/my_feedbacks')



#OWNER##

def evOwnerHome(request):
    return render(request,'EV_Owner/evOwnerHome.html')


def addStation(request):
    print("SESSION:", dict(request.session))
def addStation(request):
    uid = request.session.get('uid')
    print("UID FROM SESSION:", uid)

    if not uid:
        print("NO UID IN SESSION")
        return redirect('/login/')

    owner = Owner.objects.filter(loginId_id=uid).first()
    print("OWNER FOUND:", owner)

    # 🔥 AUTO-FIX HERE
    if not owner:
        print("CREATING OWNER NOW")
        login_obj = Login.objects.get(id=uid)
        owner = Owner.objects.create(
            loginId=login_obj,
            email=login_obj.email
        )
        print("OWNER CREATED:", owner.id)

    if request.method == "POST":
        Station.objects.create(
            owner=owner,
            station_name=request.POST.get('station_name'),
            location=request.POST.get('location'),
            contact_number=request.POST.get('contact_number'),
            licence_number=request.POST.get('licence_number'),
            operating_hours=request.POST.get('operating_hours'),
            charging_types=request.POST.get('charging_types'),
            price=request.POST.get('price'),
            waiting_area=request.POST.get('waiting_area'),
            image=request.FILES.get('image')
        )
        messages.success(request, "Station Added")
        return redirect('/evOwnerHome')

    return render(request, 'EV_Owner/addStation.html')



def viewStation(request):
    uid = request.session.get('uid')
    if not uid:
        return redirect('/login/')

    owner = Owner.objects.filter(loginId_id=uid).first()
    if not owner:
        messages.error(request, "Owner profile not found.")
        return redirect('/login/')

    data = Station.objects.filter(owner=owner)
    return render(request, 'EV_Owner/viewStation.html', {'data': data})





def stationUpdate(request):
    id=request.GET['id']
    data = Station.objects.filter(id=id)

    if request.method == 'POST':
        station_name = request.POST['station_name']
        location = request.POST['location']
        contact_number = request.POST['contact_number']
        licence_number = request.POST['licence_number']
        operating_hours = request.POST['operating_hours']
        charging_types=request.POST['charging_types']
        price=request.POST['price']
        waiting_area=request.POST['waiting_area']
        if 'image' in request.FILES:
            image = request.FILES['image']
            data = Station.objects.get(id=id)
            data.station_name = station_name
            data.location = location
            data.contact_number = contact_number
            data.licence_number=licence_number
            data.operating_hours=operating_hours
            data.charging_types=charging_types
            data.waiting_area=waiting_area
            data.price=price
            data.image = image
            data.save()
        else:
            Station.objects.filter(id=id).update(
                station_name=station_name,
                location=location,
                contact_number=contact_number,
                licence_number=licence_number,
                operating_hours=operating_hours,
                charging_types=charging_types,
                price=price,
                waiting_area=waiting_area,
            )
        messages.success(request, 'Profile updated successfully')
        return redirect('/viewStation')

    return render(request,'EV_Owner/stationUpdate.html',{'data':data})


def owner_viewfeedback(request):
    uid = request.session.get("uid")
    if not uid:
        return redirect('/login')
    
    # Check if user is Owner
    user = Login.objects.get(id=uid)
    if user.usertype != 'Owner':
        messages.error(request, "Unauthorized access.")
        return redirect('/login')

    owner = Owner.objects.get(loginId=user)
    data = Feedback.objects.filter(station__owner=owner)
    return render(request, 'EV_Owner/owner_viewfeedback.html', {'data': data})


def owner_paidview(request):
    uid=request.session.get("uid")
    owner = Owner.objects.get(loginId=uid)
    data = Booking.objects.filter(owner=owner)
    return render(request,'EV_Owner/owner_paidview.html',{'data':data})

def deletehistory(request):
    id=request.GET.get('id')
    data=Booking.objects.get(id=id)
    data.delete()
    return redirect('/owner_paidview/')

def deleteStation(request):
    id = request.GET.get('id')
    station = Station.objects.filter(id=id).first()
    if station:
        station.delete()
        messages.success(request, "Station deleted successfully.")
    else:
        messages.error(request, "Station not found.")
    return redirect('/viewStation')