from django.urls import path
from .views import EmployeeAPI, NewMemberAPI, FunctionEventAPI, MoiTransactionAPI, MoiTransactionFilterAPI, FilterUserAPI, GetMyTransactionBasedFilterAPI

urlpatterns = [
    path('employees/', EmployeeAPI.as_view(), name='employee-list'),
    path('employees/<int:pk>/', EmployeeAPI.as_view(), name='employee-detail'),

    # New Members API
    path('get/new-members/', NewMemberAPI.as_view(), name='new-member-list'),
    path('get/new-members/<int:pk>/', NewMemberAPI.as_view(), name='new-member-detail'),
    # Post New Members API
    path('create/new-members/', NewMemberAPI.as_view(), name='create-new-member'),
    # Put New Members API
    path('update/new-members/<int:pk>/', NewMemberAPI.as_view(), name='update-new-member'),
    # Delete New Members API
    path('delete/new-members/<int:pk>/', NewMemberAPI.as_view(), name='delete-new-member'),

    # Event API
    path('get/events/', FunctionEventAPI.as_view(), name='event-list'),
    path('get/events/<int:pk>/', FunctionEventAPI.as_view(), name='event-detail'),
    # Post Event API
    path('create/events/', FunctionEventAPI.as_view(), name='create-event'),
    # Put Event API
    path('update/events/<int:pk>/', FunctionEventAPI.as_view(), name='update-event'),
    # Delete Event API
    path('delete/events/<int:pk>/', FunctionEventAPI.as_view(), name='delete-event'),

    # Moi Transaction API
    path('get/transactions/', MoiTransactionAPI.as_view(), name='transaction-list'),
    path('get/transactions/<int:pk>/', MoiTransactionAPI.as_view(), name='transaction-detail'),
    # Post Moi Transaction API
    path('create/transactions/', MoiTransactionAPI.as_view(), name='create-transaction'),
    # Put Moi Transaction API
    path('update/transactions/<int:pk>/', MoiTransactionAPI.as_view(), name='update-transaction'),
    # Delete Moi Transaction API
    path('delete/transactions/<int:pk>/', MoiTransactionAPI.as_view(), name='delete-transaction'),

    # Moi Transaction Filter API
    path('get/transactions/filter/', MoiTransactionFilterAPI.as_view(), name='transaction-filter'),

    # Filter User API
    path('get/users/filter/', FilterUserAPI.as_view(), name='user-filter'),

    # Get My Transactions Based Filter API
    path('get/my-transactions/filter/', GetMyTransactionBasedFilterAPI.as_view(), name='my-transactions-filter'),
]