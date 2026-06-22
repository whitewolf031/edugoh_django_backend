from django.urls import path, include

urlpatterns = [
    path('', include('api.swagger.urls')),

    path('v1/', include([

        path('user-auth/', include('apps.user_auth.urls')),
        path('users/', include('apps.users.urls')),
        path('centres/', include('apps.centres.urls')),
        path('centre-requests/', include('apps.centre_requests.urls')),
        path('categories/', include('apps.categories.urls')),
        path('courses/', include('apps.courses.urls')),
        path('reviews/', include('apps.reviews.urls')),
        path('leads/', include('apps.leads.urls')),
        path('stats/', include('apps.stats.urls')),
        path('teachers/', include('apps.teachers.urls')),        
    ])),
]
