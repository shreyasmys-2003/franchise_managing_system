"""
URL configuration for franchise project.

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

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from users import views

urlpatterns = [
   
    path('admin/', admin.site.urls),

    path('addfranchise',views.addfranchise,name='addfranchise'),
    path('agentregister',views.agentregister,name='agentregister'),
    path('franchiserequest',views.franchiserequest,name='franchiserequest'),
    path('admindashboard',views.admindashboard,name='admindashboard'),
    path('viewfranchise/<int:id>',views.viewfranchise,name='viewfranchise'),
    path('fransverification',views.fransverification,name='fransverification'),
    path('manageprofile',views.manageprofile,name='manageprofile'),
    path('edit/<int:id>',views.edit,name='edit'),
    path('insert',views.insert,name='insert'),
    path('agentrequest',views.agentrequest,name='agentrequest'),
    path('viewagent',views.viewagent,name='viewagent'),
    path('admin_log',views.admin_log,name='admin_log'),
    path('logout',views.logout,name='logout'),
    path('franchise_log',views.franchise_log,name='franchise_log'),
    path('franchisedashboard',views.franchisedashboard,name='franchisedashboard'),
    path('franslogout',views.franslogout,name='franslogout'),
    path('agent_log',views.agent_log,name='agent_log'),
    path('agentdashboard',views.agentdashboard,name='agentdashboard'),
    path('agentlogout',views.agentlogout,name='agentlogout'),
    path('franchiseviewprofile',views.franchiseviewprofile,name='franchiseviewprofile'),
    path('franchiseupdate/<int:id>',views.franchiseupdate,name='franchiseupdate'),
    path('franchiseinsert',views.franchiseinsert,name='franchiseinsert'),
    path('generationleads',views.generationleads,name='generationleads'),
    path('franchiseviewlead',views.franchiseviewlead,name='franchiseviewlead'),
    path('addagent',views.addagent,name='addagent'),




    #path('agentverification',views.agentverification,name='agentverification'),

]


if settings.DEBUG:
   urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
