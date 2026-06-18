from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST


def _shell(request, title, active_menu="account", description="새 도메인 설계 후 기능을 연결할 빈 백오피스 화면입니다."):
    return render(request, "admin/shell.html", {
        "title": title,
        "active_menu": active_menu,
        "description": description,
    })


@login_required
def user_list(request):
    return _shell(request, "계정/권한 관리", "account")


@login_required
def user_create(request):
    messages.info(request, "계정 생성 기능은 새 도메인 설계 후 연결합니다.")
    return redirect("user_list")


@login_required
def user_bulk_delete(request):
    messages.info(request, "일괄 삭제 기능은 새 도메인 설계 후 연결합니다.")
    return redirect("user_list")


@login_required
def user_bulk_lock(request):
    messages.info(request, "계정 잠금 기능은 새 도메인 설계 후 연결합니다.")
    return redirect("user_list")


@login_required
def user_bulk_unlock(request):
    messages.info(request, "계정 잠금 해제 기능은 새 도메인 설계 후 연결합니다.")
    return redirect("user_list")


@login_required
def check_username(request):
    return JsonResponse({"exists": False})


@login_required
def user_create_error(request):
    return _shell(request, "계정 등록 오류", "account")


@login_required
def user_detail(request):
    return _shell(request, "계정 상세", "account")


@login_required
def user_edit(request, pk):
    messages.info(request, "계정 수정 기능은 새 도메인 설계 후 연결합니다.")
    return redirect("user_list")


@login_required
def logout_complete(request):
    return _shell(request, "로그아웃", "account")


@login_required
def user_list_filter(request):
    return _shell(request, "계정 필터", "account")


@login_required
def position_list(request):
    return _shell(request, "직책 관리", "account")


@login_required
def position_create(request):
    messages.info(request, "직책 등록 기능은 새 도메인 설계 후 연결합니다.")
    return redirect("position_list")


@login_required
def position_bulk_delete(request):
    messages.info(request, "직책 일괄 삭제 기능은 새 도메인 설계 후 연결합니다.")
    return redirect("position_list")


@login_required
def position_edit(request, pk):
    messages.info(request, "직책 수정 기능은 새 도메인 설계 후 연결합니다.")
    return redirect("position_list")


@login_required
def org_list(request):
    return _shell(request, "조직 관리", "account")


@login_required
def org_all_api(request):
    return JsonResponse({"departments": []})


@login_required
@require_POST
def org_add_members(request):
    return JsonResponse({"ok": True})


@login_required
@require_POST
def org_exclude_members(request):
    return JsonResponse({"ok": True})


@login_required
@require_POST
def org_appoint_leader(request):
    return JsonResponse({"ok": True})


@login_required
@require_POST
def org_revoke_leader(request):
    return JsonResponse({"ok": True})


@login_required
def org_dept_api(request, pk):
    return JsonResponse({"id": pk, "members": []})


@login_required
def org_member_select(request):
    return _shell(request, "조직 구성원 선택", "account")


@login_required
def org_dept_move(request):
    return _shell(request, "조직 이동", "account")


@login_required
def org_confirm(request):
    return _shell(request, "조직 변경 확인", "account")


@login_required
def code_list(request):
    return _shell(request, "기준정보 관리", "reference")


@login_required
def code_group_create(request):
    messages.info(request, "코드 그룹 등록 기능은 새 도메인 설계 후 연결합니다.")
    return redirect("code_list")


@login_required
def code_group_edit(request, group_code):
    messages.info(request, "코드 그룹 수정 기능은 새 도메인 설계 후 연결합니다.")
    return redirect("code_list")


@login_required
def code_value_create(request):
    messages.info(request, "코드 값 등록 기능은 새 도메인 설계 후 연결합니다.")
    return redirect("code_list")


@login_required
def code_value_edit(request, pk):
    messages.info(request, "코드 값 수정 기능은 새 도메인 설계 후 연결합니다.")
    return redirect("code_list")


@login_required
def code_value_delete(request):
    messages.info(request, "코드 값 삭제 기능은 새 도메인 설계 후 연결합니다.")
    return redirect("code_list")


@login_required
def notice_list(request):
    return _shell(request, "공지사항 관리", "notice")


@login_required
def notice_create(request):
    messages.info(request, "공지 등록 기능은 새 도메인 설계 후 연결합니다.")
    return redirect("notice_list")


@login_required
def notice_bulk_delete(request):
    messages.info(request, "공지 일괄 삭제 기능은 새 도메인 설계 후 연결합니다.")
    return redirect("notice_list")


@login_required
def notice_attachment_download(request, pk):
    return JsonResponse({"ok": False, "error": "첨부파일 기능은 초기화되었습니다."}, status=404)


@login_required
def notice_detail(request, pk):
    return _shell(request, "공지사항 상세", "notice")


@login_required
def notice_edit(request, pk):
    messages.info(request, "공지 수정 기능은 새 도메인 설계 후 연결합니다.")
    return redirect("notice_list")


@login_required
def notice_delete(request, pk):
    messages.info(request, "공지 삭제 기능은 새 도메인 설계 후 연결합니다.")
    return redirect("notice_list")


@login_required
def dashboard_notice_list(request):
    return render(request, "dashboard/notice_shell.html", {"title": "공지사항"})


@login_required
def dashboard_notice_detail(request, pk):
    return redirect("dashboard_notice_list")


@login_required
def menu_manage(request):
    return _shell(request, "메뉴 관리", "menu_manage")


@login_required
def system_log_list(request):
    return _shell(request, "시스템 로그", "log")


@login_required
def user_activity_log_list(request):
    return _shell(request, "사용자 활동 로그", "log")
