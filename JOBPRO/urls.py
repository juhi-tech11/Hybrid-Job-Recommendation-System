"""
URL configuration for JOBPRO project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import logout
from django.contrib import messages
from django.contrib.messages import get_messages


#below function is for removing red message which was showing on admin side
#that is you are authenticated as xyz but cannot access admin
def clean_admin(request):
    if request.user.is_authenticated and not request.user.is_staff:
        logout(request)

        # Clear stored messages
        storage = get_messages(request)
        for _ in storage:
            pass

    return admin.site.login(request)


urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include('job_rec.urls'))
]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)



# message tag
from django.contrib.messages import constants as messages
MESSAGE_TAGS = {
    messages.ERROR: 'danger',
    messages.SUCCESS: 'success',
    messages.INFO: 'info',
    messages.WARNING: 'warning',
}
