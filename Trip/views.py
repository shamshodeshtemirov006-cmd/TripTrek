from django.shortcuts import render, redirect, get_object_or_404
from .models import Places, Restaurants, Hotels, Tours, Expenses, Favorite
from .forms import TourForm, ExpensesForm, UserRegisterForm, ProfileUpdateForm, UserUpdateForm, CommentForm, Comment
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse

# Create your views here.

from django.utils import translation
from django.shortcuts import redirect
LANGUAGE_SESSION_KEY = 'django_language'

def tilni_ozgartirish(request, til_kodi):
    request.session[LANGUAGE_SESSION_KEY] = til_kodi
    translation.activate(til_kodi)
    response = redirect('/')  # Yoki boshqa kerakli URL
    response.set_cookie('django_language', til_kodi)
    return response


def index(request):
    title = 'TripTrek | Home'
    places = Places.objects.all()
    query = request.GET.get('q')
    lang = request.LANGUAGE_CODE

    if query:
        if lang == 'uz':
            places = places.filter(title_uz__icontains=query)
        elif lang == 'ru':
            places = places.filter(title_ru__icontains=query)
        elif lang == 'en':
            places = places.filter(title_en__icontains=query)

    return render(request, 'trip/index.html', {
        'title': title,
        'places': places,
        'query': query
    })

def place_detail(request, id):
    title = f'TripTrek | {Places.objects.get(id=id).title_uz} Restaurant'
    place = Places.objects.get(id=id)
   
    comments = place.comments.all().order_by('-created_at')  # joyga bog‘langan izohlar
     # Eng mashhur joylar (ko‘rishlar soni bo‘yicha)
    popular_places = Places.objects.order_by('-views_count')[:5]  # eng ko‘p ko‘rilgan 5 tasi

    if request.method == 'POST':
        if request.user.is_authenticated:
            form = CommentForm(request.POST)
            if form.is_valid():
                comment = form.save(commit=False)
                comment.user = request.user
                comment.place = place
                comment.save()
                
                return redirect('place_detail', id=place.id)
        else:
            
            return redirect('login')
    else:
        form = CommentForm()

    return render(request, 'trip/place_detail.html', {'place': place, 'title': title, 'form': form, 'comments': comments, 'popular_places': popular_places})

def restaurant(request):
    title = 'TripTrek | Restaurant'
    restaurants = Restaurants.objects.all()
    comments = Comment.objects.all()
    query = request.GET.get('q')
    lang = request.LANGUAGE_CODE

    if query:
        if lang == 'uz':
            restaurants = restaurants.filter(title_uz__icontains=query)
        elif lang == 'ru':
            restaurants = restaurants.filter(title_ru__icontains=query)
        elif lang == 'en':
            restaurants = restaurants.filter(title_en__icontains=query)

    return render(request, 'trip/restaurants.html', {'restaurants': restaurants, 'title': title, 'comments': comments, 'query': query})

def restaurant_detail(request, id):
    restaurant = Restaurants.objects.get(id=id)
    title = f'TripTrek | {Restaurants.objects.get(id=id).title_uz} Restaurant'

    comments = restaurant.comments.all().order_by('-created_at')  # joyga bog‘langan izohlar
    popular_restaurants = Restaurants.objects.order_by('-views_count')[:5]  # eng ko‘p ko‘rilgan 5 tasi
    if request.method == 'POST':
        if request.user.is_authenticated:
            form = CommentForm(request.POST)
            if form.is_valid():
                comment = form.save(commit=False)
                comment.user = request.user
                comment.restaurant = restaurant
                comment.save()
                
                return redirect('restaurant_detail', id=restaurant.id)
        else:
            
            return redirect('login')
    else:
        form = CommentForm()
    return render(request, 'trip/restaurant_detail.html', {'restaurant': restaurant, 'title': title, 'form': form, 'comments': comments, 'popular_restaurants': popular_restaurants})

def hotel(request):
    title = 'TripTrek | Hotel'
    hotels = Hotels.objects.all()
    comments = Comment.objects.all()

    query = request.GET.get('q')
    lang = request.LANGUAGE_CODE

    if query:
        if lang == 'uz':
            hotels = hotels.filter(title_uz__icontains=query)
        elif lang == 'ru':
            hotels = hotels.filter(title_ru__icontains=query)
        elif lang == 'en':
            hotels = hotels.filter(title_en__icontains=query)
    return render(request, 'trip/hotels.html', {'hotels': hotels, 'title': title , 'comments': comments, 'query': query})

def hotel_detail(request, id):
    
    hotel = Hotels.objects.get(id=id)
    title = f'TripTrek | {Hotels.objects.get(id=id).title_uz} Hotel'

    comments = hotel.comments.all().order_by('-created_at')  # joyga bog‘langan izohlar
    popular_hotels = Hotels.objects.order_by('-views_count')[:5]  # eng ko‘p ko‘rilgan 5 tasi
    if request.method == 'POST':
        if request.user.is_authenticated:
            form = CommentForm(request.POST)
            if form.is_valid():
                comment = form.save(commit=False)
                comment.user = request.user
                comment.hotel = hotel
                comment.save()
                
                return redirect('hotel_detail', id=hotel.id)
        else:
            
            return redirect('login')
    else:
        form = CommentForm()
    return render(request, 'trip/hotel_detail.html', {'hotel': hotel, 'title': title, 'form': form, 'comments': comments, 'popular_hotels': popular_hotels})

@login_required
def tours_list(request):
    title = 'TripTrek | Tours'
    tours = Tours.objects.filter(user=request.user)  # faqat login bo‘lgan userni chiqaradi
    return render(request, 'trip/tours.html', {'tours': tours, 'title': title})

@login_required
def tour_create(request):
    form = TourForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        tour = form.save(commit=False)
        tour.user = request.user   # faqat shu userniki bo‘ladi
        tour.save()
        return redirect('tours')
    return render(request, 'trip/tour_form.html', {
        'form': form,
        'title_uz': 'Yangi tur qo‘shish',
        'title_ru': 'Добавить тур',
        'title_en': 'Add tour'
    })

def tour_delete(request, id):
    tours =Tours.objects.get(id=id, user=request.user)
    if request.method == 'POST':
        tours.delete()
    return redirect('tours')
@login_required
def tour_edit(request, id):
    tour = get_object_or_404(Tours, id=id, user=request.user)  # faqat userning turi
    form = TourForm(request.POST or None, request.FILES or None, instance=tour)
    if form.is_valid():
        form.save()
        return redirect('tours')
    return render(request, 'trip/tour_form.html', {
        'form': form,
        'title_uz': 'Tur tahrirlash : ' + (tour.title_uz or ''),
        'title_ru': 'Редактировать тур : ' + (tour.title_ru or ''),
        'title_en': 'Edit tour : ' + (tour.title_en or ''),
    })
@login_required
def expenses_list(request):
    title = 'TripTrek | Expenses'
    expenses = Expenses.objects.filter(user=request.user).order_by('-added_date')
    return render(request, 'trip/expenses_list.html', {'expenses': expenses, 'title': title})


@login_required
def expense_create(request):
    form = ExpensesForm(request.POST or None)
    if form.is_valid():
        expense = form.save(commit=False)
        expense.user = request.user  # faqat shu userga bog‘lanadi
        expense.save()
        return redirect('expenses_list')
    return render(request, 'trip/expense_form.html', {'form': form})

@login_required
def expense_edit(request, pk):
    expense = get_object_or_404(Expenses, pk=pk, user=request.user)  # faqat shu userning xarajati
    form = ExpensesForm(request.POST or None, instance=expense)
    if form.is_valid():
        form.save()
        return redirect('expenses_list')
    return render(request, 'trip/expense_form.html', {'form': form})


@login_required
def expense_delete(request, pk):
    expense = get_object_or_404(Expenses, pk=pk, user=request.user)  # faqat shu userning xarajati
    if request.method == 'POST':
        expense.delete()
        return redirect('expenses_list')
    return render(request, 'trip/expense_confirm_delete.html', {'expense': expense})


def register(request):
    title = 'TripTrek | Register'
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Muvaffaqiyatli ro‘yxatdan o‘tdingiz!")
            return redirect('profile')
    else:
        form = UserRegisterForm()
    return render(request, 'trip/registeration/register.html', {'form': form, 'title': title})


def login_view(request):
    title = 'TripTrek | Login'
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('profile')
        else:
            messages.error(request, "Login yoki parol noto‘g‘ri.")
    return render(request, 'trip/registeration/login.html', {'title': title})


@login_required
def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def profile(request):
    title = 'TripTrek | Profile'
    return render(request, 'trip/registeration/profile.html', {'title': title})


@login_required
def profile_edit(request):
    title = 'TripTrek | Profile Edit'
    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user.profile)
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            return redirect('profile')
    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = ProfileUpdateForm(instance=request.user.profile)
    return render(request, 'trip/registeration/profile_edit.html', {
        'form': user_form,
        'profile_form': profile_form,
        'title': title
    })



@login_required
def add_to_favourites(request, place_id):
    
    place = get_object_or_404(Places, id=place_id)

    if not Favorite.objects.filter(user=request.user, place=place).exists():
        Favorite.objects.create(user=request.user, place=place)
        messages.success(request, "Sevimlilarga qo‘shildi.")
    else:
        messages.info(request, "Bu joy allaqachon sevimlilarda.")

    return redirect('index')


@login_required
def favourite_places(request):
    title = 'TripTrek | Favourites'
    favourites = Favorite.objects.filter(user=request.user).select_related('place')
    return render(request, 'trip/favourites.html', {'favourites': favourites, 'title': title})


@login_required
def remove_favorite(request, place_id):
    place = get_object_or_404(Places, id=place_id)
    Favorite.objects.filter(user=request.user, place=place).delete()
    return redirect('favourites')  # Sevimlilar sahifasiga qaytaradi

















