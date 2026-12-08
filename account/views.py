from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from django.contrib.auth.models import Group
from .forms import RegisterForm, UserInfoForm
from django.contrib.auth.decorators import login_required


@login_required
def profile(request):

    if request.method == 'POST':
        form = UserInfoForm(
            request.POST,
            request.FILES,
            instance=request.user
        )

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'اطلاعات شما با موفقیت به‌روزرسانی شد.'
            )

            return redirect('profile')

    else:

        form = UserInfoForm(
            instance=request.user
        )

    context = {
        'form': form,
        'user': request.user,
    }

    return render(
        request,
        'account/profile.html',
        context
    )


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home_page')

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()

            member_group = Group.objects.get(name='Member')
            user.groups.add(member_group)

            login(request, user)

            messages.success(
                request,
                'ثبت نام با موفقیت انجام شد.'
            )

            return redirect('home_page')

    else:
        form = RegisterForm()

    return render(
        request,
        'account/register.html',
        {'form': form}
    )


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home_page')

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)

            messages.success(
                request,
                'با موفقیت وارد حساب کاربری شدید.'
            )

            return redirect('home_page')

        messages.error(
            request,
            'نام کاربری یا رمز عبور اشتباه است'
        )

    return render(
        request,
        'account/login.html'
    )


def logout_view(request):
    logout(request)
    messages.success(
        request,
        'با موفقیت از حساب کاربری خارج شدید'
    )
    return redirect('home_page')
