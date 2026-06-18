from django.urls import path
from . import views

urlpatterns = [
    # 사용자 관리
    path('', views.user_list, name='user_list'),
    path('create/', views.user_create, name='user_create'),
    path('check-username/', views.check_username, name='check_username'),
    path('bulk-delete/', views.user_bulk_delete, name='user_bulk_delete'),
    path('bulk-lock/', views.user_bulk_lock, name='user_bulk_lock'),
    path('bulk-unlock/', views.user_bulk_unlock, name='user_bulk_unlock'),
    path('create/error/', views.user_create_error, name='user_create_error'),
    path('detail/', views.user_detail, name='user_detail'),
    path('<int:pk>/edit/', views.user_edit, name='user_edit'),
    path('logout/complete/', views.logout_complete, name='logout_complete'),
    path('filter/', views.user_list_filter, name='user_list_filter'),
    # 직위 관리
    path('positions/', views.position_list, name='position_list'),
    path('positions/create/', views.position_create, name='position_create'),
    path('positions/bulk-delete/', views.position_bulk_delete, name='position_bulk_delete'),
    path('positions/<int:pk>/edit/', views.position_edit, name='position_edit'),

    # 조직 관리
    path('organizations/', views.org_list, name='org_list'),
    path('organizations/all/api/', views.org_all_api, name='org_all_api'),
    path('organizations/add-members/', views.org_add_members, name='org_add_members'),
    path('organizations/exclude-members/', views.org_exclude_members, name='org_exclude_members'),
    path('organizations/appoint-leader/', views.org_appoint_leader, name='org_appoint_leader'),
    path('organizations/revoke-leader/', views.org_revoke_leader, name='org_revoke_leader'),
    path('organizations/<int:pk>/api/', views.org_dept_api, name='org_dept_api'),
    path('organizations/member-select/', views.org_member_select, name='org_member_select'),
    path('organizations/dept-move/', views.org_dept_move, name='org_dept_move'),
    path('organizations/confirm/', views.org_confirm, name='org_confirm'),

    # 공통 코드 관리
    path('codes/', views.code_list, name='code_list'),
    path('codes/group/create/', views.code_group_create, name='code_group_create'),
    path('codes/group/<str:group_code>/edit/', views.code_group_edit, name='code_group_edit'),
    path('codes/value/create/', views.code_value_create, name='code_value_create'),
    path('codes/value/<int:pk>/edit/', views.code_value_edit, name='code_value_edit'),
    path('codes/value/delete/', views.code_value_delete, name='code_value_delete'),

    # 공지사항 관리
    path('notice/', views.notice_list, name='notice_list'),
    path('notice/create/', views.notice_create, name='notice_create'),
    path('notice/bulk-delete/', views.notice_bulk_delete, name='notice_bulk_delete'),
    path('notice/attachment/<int:pk>/download/', views.notice_attachment_download, name='notice_attachment_download'),
    path('notice/<int:pk>/', views.notice_detail, name='notice_detail'),
    path('notice/<int:pk>/edit/', views.notice_edit, name='notice_edit'),
    path('notice/<int:pk>/delete/', views.notice_delete, name='notice_delete'),

    # 대시보드용 공지사항 (일반 사용자 열람)
    path('notices/', views.dashboard_notice_list, name='dashboard_notice_list'),
    path('notices/<int:pk>/', views.dashboard_notice_detail, name='dashboard_notice_detail'),

    # 메뉴 관리
    path('menu-manage/', views.menu_manage, name='menu_manage'),

    # 로그 및 연동 관리
    path('log/system/', views.system_log_list, name='system_log_list'),
    path('log/user-activity/', views.user_activity_log_list, name='user_activity_log_list'),
]
