from django.shortcuts import render, redirect
from django.core.files.storage import FileSystemStorage
from django.utils.datastructures import MultiValueDictKeyError
from .models import institutionsdb
from django.contrib.auth import authenticate, login
from django.contrib import messages
from webapp.models import registrationdb, contactdb, Feedback
from django.contrib.auth.decorators import user_passes_test

# Create your views here.

def index_page(request):
    institution = institutionsdb.objects.count()
    users = registrationdb.objects.count()
    data = contactdb.objects.count()
    return render(request,"index_page.html",{'institution':institution,'users':users,'data':data})
def add_institutions(request):
    return render(request,"add_institutions.html")
def add_institutions_data(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        phone = request.POST.get("phone")
        country = request.POST.get("country")
        city = request.POST.get("city")
        address = request.POST.get("address")
        description = request.POST.get("description")
        image_logo = request.FILES["image_logo"]
        obj = institutionsdb(institution_name=name,institution_email=email,institution_password=password,institution_phone=phone,institution_country=country,institution_city=city,institution_address=address,institution_description=description,institution_image_logo=image_logo)
        obj.save()
        return redirect(add_institutions)
def view_institutions(request):
    data = institutionsdb.objects.all()
    return render(request,"view_institution.html",{'data':data})
def edit_institutions(request,institution_id):
    institution = institutionsdb.objects.get(id=institution_id)
    return render(request,"edit_institutions.html",{'institution':institution})
def update_institutions(request,inst_id):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        phone = request.POST.get("phone")
        country = request.POST.get("country")
        city = request.POST.get("city")
        address = request.POST.get("address")
        description = request.POST.get("description")
        try:
            img = request.FILES['image_logo']
            fs = FileSystemStorage()
            file = fs.save(img.name, img)
        except:
            file = institutionsdb.objects.get(id=inst_id).institution_image_logo
        institutionsdb.objects.filter(id=inst_id).update(institution_name=name,institution_email=email,institution_password=password,institution_phone=phone,institution_country=country,institution_city=city,institution_address=address,institution_description=description,institution_image_logo=file)
        return redirect(view_institutions)
def delete_institution(request,i_id):
    institution = institutionsdb.objects.filter(id=i_id)
    institution.delete()
    return redirect(view_institutions)
def admin_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None and user.is_superuser:   # Only allows admin users
            login(request, user)
            return redirect('index_page')      # name in urls
        else:
            messages.error(request, "Invalid Username or Password")
            return render(request, "admin_login.html")

    return render(request, "admin_login.html")

def admin_logout(request):
    request.session.flush()
    return redirect("home_page")

def view_users(request):
    # Optional: restrict to admin session
    if not request.user.is_authenticated or not request.user.is_superuser:
        return redirect("admin_login")

    users = registrationdb.objects.all().order_by("-id")
    return render(request, "view_users.html", {"users": users})

def view_messages(request):
    data = contactdb.objects.all().order_by('-id')
    return render(request, "view_messages.html", {"data": data})

def delete_message(request, message_id):
    msg = contactdb.objects.get(id=message_id)
    msg.delete()
    messages.success(request, "Message deleted successfully!")
    return redirect('view_messages')


def is_admin(user):
    return user.is_authenticated and user.is_superuser


@user_passes_test(is_admin, login_url='admin_login')
def institution_feedbacks(request):
    feedbacks = Feedback.objects.select_related(
        'institution', 'course', 'job', 'program', 'internship'
    ).order_by('-created_at')

    return render(request, "admin_institution_feedbacks.html", {
        "feedbacks": feedbacks
    })





