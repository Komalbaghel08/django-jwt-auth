from rest_framework import routers
from app.views import StudentViewSet
from rest_framework.routers import DefaultRouter
from app.views import TeacherViewSet


router = DefaultRouter()
router.register('Student', StudentViewSet, basename='user')
urlpatterns = router.urls

router = DefaultRouter()
router.register('Teacher', TeacherViewSet, basename='user')
urlpatterns = router.urls