"""
URL configuration for yuksalish project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from users.views import RegisterView, LoginView
from schools.views import (
    SchoolCreateView,
    ClassCreateView,
    SubjectCreateView,
    TeacherSubjectClassCreateView
)
from attendance.views import AttendanceCreateView, ParentAttendanceListView
from grades.views import GradeCreateView, ParentGradeListView
from coins.views import (
    CoinTransactionCreateView,
    ParentCoinListView,
    StudentCoinBalanceView
)
from timetable.views import (
    LessonCreateView,
    TeacherLessonsView,
    ParentClassLessonsView,
)
from dashboard.views import SuperAdminDashboard, SchoolAdminDashboard, ParentDashboard
from attendance.views import MyAttendanceView
urlpatterns = [
    path("admin/", admin.site.urls),
    # Auth
    path("api/register/", RegisterView.as_view(), name="register"),
    path("api/login/", LoginView.as_view(), name="login"),
    path("api/school/create/", SchoolCreateView.as_view()),
    path("api/class/create/", ClassCreateView.as_view()),
    path("api/subject/create/", SubjectCreateView.as_view()),
    path("api/teacher-subject-class/create/", TeacherSubjectClassCreateView.as_view()),
    path("api/attendance/create/", AttendanceCreateView.as_view()),
    path("api/attendance/my/", ParentAttendanceListView.as_view()),
    path("api/grade/create/", GradeCreateView.as_view()),
    path("api/grade/my/", ParentGradeListView.as_view()),
    path("api/coin/create/", CoinTransactionCreateView.as_view()),
    path("api/coin/my/", ParentCoinListView.as_view()),
    path("api/coin/balance/<int:student_id>/", StudentCoinBalanceView.as_view()),
    path("api/lesson/create/", LessonCreateView.as_view()),
    path("api/lesson/teacher/", TeacherLessonsView.as_view()),
    path("api/lesson/my-class/", ParentClassLessonsView.as_view()),
    path("api/dashboard/super-admin/", SuperAdminDashboard.as_view()),
    path("api/dashboard/school-admin/", SchoolAdminDashboard.as_view()),
    path("api/dashboard/parent/", ParentDashboard.as_view()),
    path("api/attendance/my/", MyAttendanceView.as_view()),
]
