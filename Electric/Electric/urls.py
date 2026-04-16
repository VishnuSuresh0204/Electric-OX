"""
URL configuration for Electric project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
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
from myapp import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    path('',views.index),
    path('login/',views.login),
    path('userRegister/',views.userRegister),


    # path('ad',views.admin),
    path('adminHome/',views.adminHome),
    path('users/',views.users),
    path('owners/',views.owners),
    path('ApproveOwner/',views.ApproveOwner),
    path('deleteOwner/',views.deleteOwner),
    path('deleteUser/',views.deleteUser),
    path('viewfeedback/',views.viewfeedback),
    path('user_details/<int:id>/',views.user_details),
    path('block_user/<int:id>/',views.block_user),
    path('unblock_user/<int:id>/',views.unblock_user),
    path('owner_details/<int:id>/',views.owner_details),
    path('block_owner/<int:id>/',views.block_owner),
    path('unblock_owner/<int:id>/',views.unblock_owner),


    ##USER##
    path('userHome/',views.userHome),
    path('userviewStation/',views.userviewStation),
    path('bookStation/',views.bookStation),
    path('view/',views.view),
    path('bookview/',views.bookview),
    path('make_payment/',views.make_payment),
    path('paidview/',views.paidview),
    path('give_feedback/<int:booking_id>/',views.give_feedback),
    path('my_feedbacks/',views.my_feedbacks),
    path('edit_feedback/<int:feedback_id>/',views.edit_feedback),
    path('delete_feedback/<int:feedback_id>/',views.delete_feedback),


    ##OWNER##
    path('ownerRegister/',views.ownerRegister),
    path('evOwnerHome/',views.evOwnerHome),
    path('addStation/',views.addStation),
    path('viewStation/',views.viewStation),
    path('stationUpdate/',views.stationUpdate),  
    path('deleteStation/',views.deleteStation),  
    path('owner_viewfeedback/',views.owner_viewfeedback),  
    path('owner_paidview/',views.owner_paidview),  
    path('deletehistory/',views.deletehistory),  
    
    
]
if settings.DEBUG:  # Serve media files only in development
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
