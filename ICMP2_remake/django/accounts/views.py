import re

from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import redirect, render


def _validate_username(value):
    if not value:
        return "아이디를 입력해주세요."
    if not re.fullmatch(r"[a-zA-Z0-9]+", value):
        return "아이디는 영문 또는 숫자만 입력할 수 있습니다."
    if not (4 <= len(value) <= 20):
        return "아이디를 4~20자로 입력해주세요."
    return None


def _validate_password(value):
    if not value:
        return "비밀번호를 입력해주세요."
    if len(value) < 8:
        return "비밀번호를 8자 이상 입력해야 합니다."
    return None


def login_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        username = request.POST.get("username", "")
        password = request.POST.get("password", "")
        username_error = _validate_username(username)
        password_error = _validate_password(password)

        if username_error or password_error:
            return render(request, "accounts/login.html", {
                "username": username,
                "username_error": username_error,
                "password_error": password_error,
            })

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("dashboard")

        return render(request, "accounts/login.html", {
            "username": username,
            "auth_error": "아이디 또는 비밀번호가 올바르지 않습니다.",
        })

    return render(request, "accounts/login.html")


def logout_view(request):
    logout(request)
    return redirect("login")


@login_required
def profile_view(request):
    return render(request, "accounts/profile.html")


@login_required
def change_password_view(request):
    if request.method != "POST":
        return JsonResponse({"ok": False, "error": "잘못된 요청입니다."}, status=405)

    current = request.POST.get("current_password", "")
    new_pw = request.POST.get("new_password", "")
    confirm = request.POST.get("confirm_password", "")

    if not request.user.check_password(current):
        return JsonResponse({"ok": False, "field": "current", "error": "현재 비밀번호가 일치하지 않습니다."})
    if len(new_pw) < 8:
        return JsonResponse({"ok": False, "field": "new", "error": "새 비밀번호는 8자 이상이어야 합니다."})
    if new_pw != confirm:
        return JsonResponse({"ok": False, "field": "confirm", "error": "새 비밀번호가 일치하지 않습니다."})

    request.user.set_password(new_pw)
    request.user.save()
    update_session_auth_hash(request, request.user)
    return JsonResponse({"ok": True})
